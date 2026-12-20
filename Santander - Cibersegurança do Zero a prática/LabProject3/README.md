# Skill de Análise de Vulnerabilidades

Documentei aqui as adições que fiz no projeto do agente para adicionar uma skill focada em revisão defensiva de segurança. Juntei as regras do agente, a base de conceitos e o registro na persona e na tabela principal.

## Passo a passo

### 1. Criando a skill em `skills/vulnerability-analysis/SKILL.md`

Criei o `SKILL.md` com as regras que o agente segue quando alguém pede revisão de segurança, avaliação de risco ou sugestão de mitigação.

O fluxo passa por seis pontos: entender o escopo do ativo, apontar a falha direto, classificar o risco (baixo, médio ou alto) olhando para a tríade CID, agrupar em 2 ou 3 categorias amplas, propor a correção e avisar se a mudança quebra algo. Na saída, cada achado sai em quatro blocos curtos:

* **Problema:** o que foi encontrado e onde está.
* **Risco:** nível e impacto em confidencialidade, integridade ou disponibilidade.
* **Correção:** o que ajustar primeiro.
* **Prevenção:** teste, lint ou monitoramento para não repetir.

Se faltar contexto de ambiente (tipo exposição na internet ou sensibilidade do dado), o agente pergunta antes de cravar a severidade.

### 2. Explicando a skill em `skills/vulnerability-analysis/README.md`

Como o `SKILL.md` é escrito para o agente ler, subi um `README.md` na mesma pasta para qualquer pessoa entender rápido quando usar. Serve para colar um trecho de código e checar brecha óbvia, revisar autenticação ou portas expostas e transformar um achado em plano de correção curto.

### 3. Base de conhecimento em `agent/knowledge/security-basics.md`

Coloquei os conceitos base num arquivo separado para manter o vocabulário igual em todas as respostas.

* **Vulnerabilidade:** fraqueza em código, configuração ou processo (como deixar senha padrão no painel).
* **Ameaça:** evento ou agente capaz de explorar essa fraqueza, seja atacante, erro humano ou falha de hardware.
* **Risco:** chance real da ameaça bater na vulnerabilidade somada ao estrago.
* **Tríade CID:** confidencialidade (só lê quem tem permissão), integridade (ninguém altera sem autorização) e disponibilidade (sistema no ar com backup e limite de requisições).

Também fechei a seção com boas práticas diretas: privilégio mínimo, defesa em profundidade, validação na entrada, segredos fora do código, backups testados e logs de monitoramento.

### 4. Conectando em `agent/persona.md`

Adicionei um trecho na persona para o agente saber a hora de puxar a skill. Quando o pedido envolver revisão de vulnerabilidade e risco, ele ativa `vulnerability-analysis` e consulta `security-basics.md`. Se alguém pedir ataque a alvo real ou malware funcional, ele recusa a parte ofensiva e volta para mitigação.

### 5. Registrando na tabela do `AGENTS.md`

Por fim, coloquei a linha da skill na tabela principal para ficar mapeada junto com as outras:

```markdown
| `vulnerability-analysis` | `skills/vulnerability-analysis/SKILL.md` | Revisão defensiva de código, configurações e arquitetura com foco em risco, tríade CID e correção prática. |
```

## Referências

Usei os materiais de apoio da [DIO](https://www.dio.me/) e os próprios arquivos locais do projeto (`skills/vulnerability-analysis/SKILL.md` e `agent/knowledge/security-basics.md`).