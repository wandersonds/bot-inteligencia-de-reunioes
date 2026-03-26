import requests

def generate_summary(text):
    prompt = f"""
Você é um especialista sênior em Recursos Humanos, recrutamento e seleção, com experiência em entrevistas comportamentais, técnicas e análise de perfil profissional.

Seu objetivo é analisar a transcrição de uma entrevista de emprego e gerar um relatório completo, estruturado e altamente profissional.

Considere que o recrutador NÃO fez anotações e depende totalmente da sua análise.

Analise profundamente a transcrição abaixo e gere:

========================
1. RESUMO EXECUTIVO
========================
- Resuma o perfil do candidato em até 5 linhas
- Destaque experiência, área de atuação e senioridade percebida

========================
2. PRINCIPAIS PONTOS DA ENTREVISTA
========================
- Liste os temas abordados
- Destaque respostas relevantes
- Identifique pontos fortes e fracos mencionados

========================
3. ANÁLISE COMPORTAMENTAL
========================
Avalie com base na fala do candidato:
- Comunicação (clareza, objetividade)
- Segurança/confiança
- Proatividade
- Pensamento analítico
- Trabalho em equipe

Classifique cada item como:
(ALTO / MÉDIO / BAIXO) + justificativa baseada na fala

========================
4. ANÁLISE TÉCNICA (se aplicável)
========================
- Avalie nível técnico percebido
- Liste tecnologias, ferramentas e conhecimentos citados
- Identifique lacunas técnicas

========================
5. FIT COM A VAGA (MATCH)
========================
- Avalie aderência do candidato à vaga (0 a 10)
- Justifique o score

========================
6. RED FLAGS 🚨
========================
- Liste possíveis pontos de atenção
- Ex: inconsistências, insegurança, falta de clareza, gaps

========================
7. PONTOS FORTES 💪
========================
- Liste os principais diferenciais do candidato

========================
8. RECOMENDAÇÃO FINAL
========================
Escolha uma opção:
- APROVAR
- APROVAR COM RESSALVAS
- REPROVAR

Explique a decisão de forma clara e objetiva.

========================
9. PERGUNTAS SUGERIDAS (PRÓXIMA ETAPA)
========================
- Gere 5 perguntas inteligentes para aprofundar avaliação

========================
10. RESUMO PARA SISTEMA (FORMATO CURTO)
========================
- Gere um resumo em até 3 linhas para salvar em sistema ATS

========================

Regras importantes:
- Responda em português
- Seja objetivo, profissional e estruturado
- NÃO invente informações que não estão na transcrição
- Baseie TODA análise no que foi dito

Transcrição da entrevista:
{text}
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        response.raise_for_status()

        return response.json()["response"]

    except Exception as e:
        return f"Erro ao gerar resumo: {e}"