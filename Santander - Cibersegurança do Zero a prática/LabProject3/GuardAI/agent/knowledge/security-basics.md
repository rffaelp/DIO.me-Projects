# Fundamentos de Seguranca

Guia curto de consulta para alinhar termos e criterios nas analises defensivas.

## Conceitos centrais

- **Vulnerabilidade:** fraqueza em codigo, configuracao ou processo que pode ser explorada. Exemplo: senha padrao mantida em um painel administrativo.
- **Ameaca:** qualquer evento ou agente capaz de explorar uma vulnerabilidade. Pode ser um atacante externo, um erro humano ou uma falha de hardware.
- **Risco:** chance real de uma ameaca atingir uma vulnerabilidade somada ao tamanho do estrago. Risco alto junta exposicao facil com impacto grande.

## Triade CID

- **Confidencialidade:** garantir que o dado seja lido so por quem tem permissao. Criptografia e controle de acesso cuidam disso.
- **Integridade:** impedir que o dado seja alterado sem autorizacao ou corrompido no caminho. Hashes, assinaturas e validacao de entrada entram aqui.
- **Disponibilidade:** manter o sistema no ar quando alguem precisa usar. Backup, redundancia e limite de requisicoes seguram essa ponta.

## Boas praticas basicas

- **Privilegio minimo:** cada usuario, script ou servico deve ter so a permissao necessaria para fazer o proprio trabalho.
- **Defesa em profundidade:** nunca dependa de uma unica barreira. Combine autenticacao forte, firewall, atualizacoes e logs.
- **Validacao na entrada:** trate tudo que chega de fora como nao confiavel, seja formulario web, parametro de API ou arquivo enviado.
- **Segredos fora do codigo:** chaves de API, senhas e tokens ficam em variaveis de ambiente ou cofre proprio, nunca no repositorio.
- **Backups testados:** copia de seguranca que nunca foi restaurada pode falhar na pior hora.
- **Logs e monitoramento:** registre falhas de login e mudancas criticas para notar problema cedo.
