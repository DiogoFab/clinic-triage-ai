import csv
import os
import time
import logging
import json
from datetime import datetime
from dotenv import load_dotenv
from google import genai

logging.getLogger("google_genai").setLevel(logging.ERROR)

pasta_projeto = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(pasta_projeto, ".env"))

relatorio = []

caminho_entrada = os.path.join(pasta_projeto, "mensagens_recebidas.csv")
caminho_saida = os.path.join(pasta_projeto, "relatorio_atendimentos.csv")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

with open(caminho_entrada, "r", encoding="utf-8") as arquivo:
	arquivo_csv = csv.DictReader(arquivo, delimiter=",")

	for linha in arquivo_csv:
		mensagem = linha["mensagem"]
		cliente = linha["cliente"]
		
		prompt = f"""
Você é um assistente de triagem de uma clínica. Analise a mensagem do cliente abaixo e retorne APENAS um objeto JSON válido, sem crases (```) e sem texto adicional.

Regras de classificação:
1. "categoria": escolha apenas entre ["Agendamento", "Dúvida/Preço", "Cancelamento", "Outros"].
2. "prioridade": marque "ALTA" se houver dor, emergência, urgência ou necessidade para hoje; caso contrário, marque "NORMAL".
3. "resposta": escreva uma resposta curta, educada e personalizada usando o nome do cliente ({cliente}) e confirmando o próximo passo conforme a categoria.

Mensagem do cliente: "{mensagem}"

Formato obrigatório de saída:
{{"categoria": "...", "prioridade": "...", "resposta": "..."}}
"""
		try:
			resposta = client.models.generate_content(
				model="gemini-3.6-flash",
				contents=prompt
			)	

			texto_limpo = resposta.text.replace("```json", "").			replace("```", "").strip()
			resultado_ia = json.loads(texto_limpo)
		except Exception as erro:
			print(f"Aviso na API para {cliente}")
			resultado_ia = {
				"categoria": "Pendente",
				"prioridade": "REVISAR",
				"resposta": "Atendimento aguardando processamento manual."
			}
	
		relatorio.append({
			"id": linha["id"],
			"cliente": cliente,
			"contato": linha["contato"],
			"mensagem": mensagem,
			"categoria": resultado_ia["categoria"],
			"prioridade": resultado_ia["prioridade"],
			"resposta": resultado_ia["resposta"],
			"data_processamento": datetime.now().		strftime("%d/%m/%Y %H:%M:%S")
		})
		
		time.sleep(2)
		
colunas = ["id", "cliente", "contato", "mensagem", "categoria", "prioridade", "resposta", "data_processamento"]
with open(caminho_saida, "w", encoding="utf-8", newline="") as saida:
    escritor = csv.DictWriter(saida, fieldnames=colunas)
    escritor.writeheader()
    escritor.writerows(relatorio)

print(f"\nConcluído! {len(relatorio)} atendimentos salvos em relatorio_atendimentos.csv.")