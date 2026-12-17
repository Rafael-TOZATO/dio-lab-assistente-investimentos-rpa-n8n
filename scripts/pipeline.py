"""Safe demo-data extraction, normalization and n8n webhook delivery."""
from __future__ import annotations
import argparse, json, os, re, sys, time, uuid
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any
import requests
from bs4 import BeautifulSoup

DEFAULT_SOURCE = ""
ALLOWED_PROFILES = {"conservador", "moderado", "arrojado"}

def parse_brl(value: str) -> str:
    raw = re.sub(r"[^0-9,.-]", "", value).replace(".", "").replace(",", ".")
    try:
        amount = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(f"Saldo inválido: {value!r}") from exc
    if not amount.is_finite() or amount < 0:
        raise ValueError("Saldo deve ser finito e não negativo")
    return f"{amount:.2f}"

def normalize_customer(row: dict[str, str], index: int) -> dict[str, Any]:
    required = ("nome", "email", "saldo", "perfil")
    if any(not str(row.get(k, "")).strip() for k in required):
        raise ValueError(f"Registro {index}: campos obrigatórios ausentes")
    profile = row["perfil"].strip().lower()
    if profile not in ALLOWED_PROFILES:
        raise ValueError(f"Registro {index}: perfil não reconhecido")
    email = row["email"].strip()
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        raise ValueError(f"Registro {index}: e-mail inválido")
    return {"id": str(uuid.uuid5(uuid.NAMESPACE_URL, f"{email.lower()}:{index}")),
            "nome": row["nome"].strip(), "email": email,
            "saldo_brl": parse_brl(row["saldo"]), "perfil": profile}

def extract_customers(html: str) -> list[dict[str, Any]]:
    soup = BeautifulSoup(html, "html.parser")
    rows = soup.select("#clientes tbody tr")
    if not rows:
        raise ValueError("Tabela #clientes tbody tr não encontrada ou vazia")
    output=[]
    for i,row in enumerate(rows,1):
        cells=[c.get_text(" ",strip=True) for c in row.find_all("td")]
        if len(cells) != 4:
            raise ValueError(f"Registro {i}: esperado 4 colunas, recebido {len(cells)}")
        output.append(normalize_customer(dict(zip(("nome","email","saldo","perfil"),cells)),i))
    return output

def build_payload(customers: list[dict[str, Any]], source: str) -> dict[str, Any]:
    if not customers: raise ValueError("Nenhum registro para processar")
    return {"schema_version":"1.0","source":source,"mode":"demo",
            "customers":customers}

def fetch_customers(source: str, timeout: float = 15) -> list[dict[str, Any]]:
    response=requests.get(source,timeout=timeout,headers={"User-Agent":"FinanceWorkflowSkill/1.0"})
    response.raise_for_status()
    return extract_customers(response.text)

def post_webhook(url: str, payload: dict[str, Any], timeout: float=20,
                 retries: int=3, backoff: float=1.0) -> requests.Response:
    from urllib.parse import urlparse
    parsed = urlparse(url)
    if parsed.scheme not in {"https", "http"} or not parsed.hostname:
        raise ValueError("Webhook inválido: informe URL HTTP(S) completa")
    if parsed.scheme == "http" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError("Webhooks externos devem usar HTTPS")
    headers={"Content-Type":"application/json","Idempotency-Key":str(uuid.uuid5(
        uuid.NAMESPACE_URL, json.dumps(payload,sort_keys=True,ensure_ascii=False)))}
    last=None
    for attempt in range(retries+1):
        try:
            resp=requests.post(url,json=payload,headers=headers,timeout=timeout)
            resp.raise_for_status()
            return resp
        except requests.RequestException as exc:
            last=exc
            status=getattr(getattr(exc,"response",None),"status_code",None)
            if status and status < 500 and status != 429: raise
            if attempt < retries: time.sleep(backoff*(2**attempt))
    raise RuntimeError(f"Webhook falhou após {retries+1} tentativas: {last}") from last

def main() -> int:
    p=argparse.ArgumentParser(description="Extrai dados de demonstração e envia ao webhook n8n.")
    p.add_argument("--source",default=os.getenv("SOURCE_URL",DEFAULT_SOURCE))
    p.add_argument("--webhook",default=os.getenv("N8N_WEBHOOK_URL"))
    p.add_argument("--dry-run",action="store_true",help="Não envia requisição; imprime payload.")
    p.add_argument("--input-html",type=Path,help="HTML local para simulação offline.")
    p.add_argument("--timeout",type=float,default=20)
    p.add_argument("--retries",type=int,default=3)
    args=p.parse_args()
    try:
        html=args.input_html.read_text(encoding="utf-8") if args.input_html else None
        if html is None and not args.source:
            raise ValueError("Defina SOURCE_URL/--source com uma fonte autorizada ou use --input-html")
        customers=extract_customers(html) if html is not None else fetch_customers(args.source,args.timeout)
        payload=build_payload(customers,args.source if not args.input_html else str(args.input_html))
        if args.dry_run:
            print(json.dumps(payload,ensure_ascii=False,indent=2)); return 0
        if not args.webhook: raise ValueError("Defina N8N_WEBHOOK_URL ou use --dry-run")
        result=post_webhook(args.webhook,payload,args.timeout,args.retries)
        print(json.dumps({"status":"sent","http_status":result.status_code,"records":len(customers),"response":result.text[:2000]},ensure_ascii=False))
        return 0
    except (ValueError,OSError,requests.RequestException,RuntimeError) as exc:
        print(f"ERRO: {exc}",file=sys.stderr); return 2

if __name__ == "__main__": raise SystemExit(main())
