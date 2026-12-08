# iron-macro-protocol (`nutri-personal`)

Skill de **nutrição esportiva, prescrição de treino de força/hipertrofia, protocolo de cardio e avaliação biomecânica** baseada em evidências científicas, com suporte a **múltiplos perfis isolados** e **múltiplas APIs por perfil** (**Hevy Pro**, **Intervals.icu**, **Strava** e endpoints **custom**).

## Funcionalidades

- **Múltiplos Perfis Isolados:** gere perfis distintos com `python3 scripts/init.py --perfil <nome>` (ou `--listar`). Cada perfil tem seu próprio `perfil.json`, `progress.sqlite`, `integrations.json` e `keys/` com permissão `0600`.
- **Protocolo de Cardio Baseado em Evidência:** calibração de zonas (Tanaka, Karvonen, Talk Test/RPE), modelo polarizado 80/20 (Z2 + Norueguês 4×4), timing anti-interferência com musculação e tabela `cardio_executado` no SQLite (`references/treinos/cardio.md`).
- **Nutrição baseada em evidência:** cálculo de TMB (Mifflin-St Jeor), TDEE e divisão de macros (`scripts/macros.py`), respeitando gramagem **pronta/cozida**, **3 opções completas por refeição** e lista de mercado semanal (`scripts/lista_mercado.py`).
- **Prescrição de treino baseada em evidência:** volume fracionário (10–20 séries/músculo/semana), proximidade da falha (`1–3 RIR`), descanso entre séries, *double progression*, *deload* e ênfase em **posição alongada**.
- **Integrações Multi-API por Perfil:**
  - `scripts/api_config.py`: configura chaves/tokens distintos por perfil (`hevy`, `intervals_icu`, `strava`, `custom`).
  - `scripts/sync.py`: sincroniza todas as APIs ativas de um perfil (força + cardio) para o `progress.sqlite` local (e opcionalmente espelha cardios novos no Hevy com `--push-hevy`).
  - `scripts/hevy_sync.py` / `scripts/hevy_push.py`: pull de treinos (`GET /v1/workouts`), criação (`POST /v1/routines`) e atualização (`PUT /v1/routines/{id}` com `--routine-id`) de rotinas, além de envio de cardios (`--push-cardio` → `POST /v1/workouts`) com suporte a `--perfil <nome>`.

## Comandos Padrão (Perfis, APIs, Banco e Rotinas)

```bash
# 1. Criar ou listar perfis
python3 scripts/init.py --perfil joao
python3 scripts/init.py --listar

# 2. Configurar APIs diferentes por perfil
python3 scripts/api_config.py --perfil default set --provider hevy --key <SUA_CHAVE_HEVY>
python3 scripts/api_config.py --perfil joao set --provider intervals_icu --key <CHAVE_INTERVALS> --athlete-id 0
python3 scripts/api_config.py --perfil joao set --provider strava --key <ACCESS_TOKEN>
python3 scripts/api_config.py --perfil joao list

# 3. Sincronizar APIs do perfil para o SQLite local (e opcionalmente espelhar cardios no Hevy)
python3 scripts/sync.py --perfil joao --desde 2026-10-01 --dry-run
python3 scripts/sync.py --perfil joao --desde 2026-10-01 --push-hevy
python3 scripts/sync.py --perfil joao --from-app http://<HOST_APP>:8090 --dry-run

# 4. Rodar suíte de testes automatizados
pytest tests/

# 5. Exemplo de agendamento diário (cron) para manter o SQLite sempre atualizado
# 30 8 * * * python3 /caminho/nutri-personal/scripts/sync.py --perfil joao --from-app http://<HOST_APP>:8090 >/dev/null 2>&1

# 4. Calcular TDEE + macros
python3 scripts/macros.py --sexo m --idade 25 --altura 175 --peso 80 --atividade moderado --objetivo cutting

# 5. Consultar ou registrar dados no SQLite do perfil
python3 scripts/db.py --perfil joao read --table medicoes --last 5
python3 scripts/db.py --perfil joao add-medicao --data 2026-11-26 --peso 79.5
python3 scripts/db.py --perfil joao add-cardio --data 2026-11-26 --modalidade "Bike" --zona Z2 --duracao 35 --fc-media 132 --rpe 5
python3 scripts/db.py --perfil joao read --table cardio_executado --last 5

# 6. Buscar estudos científicos comprovados (PubMed: Meta-análises, Revisões e ECRs)
python3 scripts/busca_estudos.py "rest-pause hypertrophy" --limit 5
python3 scripts/busca_estudos.py "aquecimento" --local

# 7. Hevy Pro: buscar templates, criar/atualizar rotinas e enviar cardios
python3 scripts/hevy_push.py --perfil default --search "Incline Dumbbell"
python3 scripts/hevy_push.py --perfil default --file rotina.json --dry-run
python3 scripts/hevy_push.py --perfil default --file rotina.json
python3 scripts/hevy_push.py --perfil default --file rotina.json --routine-id <UUID_DA_ROTINA>
python3 scripts/hevy_push.py --perfil default --push-cardio --dry-run
```

## Referências Científicas Principais

### Treino e Hipertrofia
- **Volume semanal:** Pelland JC et al. (2025). *The Resistance Training Dose-Response: Meta-Regressions Exploring the Effects of Weekly Volume and Frequency on Muscle Hypertrophy and Strength Gain.* *Sports Medicine*.
- **Proximidade da falha (RIR):** Robinson ZP et al. (2024). *Exploring the Dose–Response Relationship Between Estimated Resistance Training Proximity to Failure, Strength Gain, and Muscle Hypertrophy: A Series of Meta-Regressions.* *Sports Medicine*.
- **Descanso entre séries:** Schoenfeld BJ et al. (2016). *Longer Interset Rest Periods Enhance Muscle Strength and Hypertrophy in Resistance-Trained Men.* *J Strength Cond Res*. [DOI:10.1519/JSC.0000000000001272](https://doi.org/10.1519/JSC.0000000000001272)
- **Faixa de repetições:** Schoenfeld BJ et al. (2017). *Strength and Hypertrophy Adaptations Between Low- vs. High-Load Resistance Training.* *J Strength Cond Res*. [DOI:10.1519/JSC.0000000000002200](https://doi.org/10.1519/JSC.0000000000002200)
- **Amplitude e posição alongada:** Wolf M et al. (2023, *IJSC* [DOI:10.47206/ijsc.v3i1.182](https://doi.org/10.47206/ijsc.v3i1.182); 2025, *PeerJ* [DOI:10.7717/peerj.18904](https://doi.org/10.7717/peerj.18904)).

### Nutrição Esportiva
- **Proteína diária:** Morton RW et al. (2018). *Br J Sports Med*. [DOI:10.1136/bjsports-2017-097608](https://doi.org/10.1136/bjsports-2017-097608)
- **Proteína em déficit:** Helms AR et al. (2014). *Int J Sport Nutr Exerc Metab*. [DOI:10.1123/ijsnem.2013-0054](https://doi.org/10.1123/ijsnem.2013-0054)
- **Resposta anabólica sem teto rígido por refeição:** Trommelen J et al. (2023). *Cell Reports Medicine*, 4(12):101324. [DOI:10.1016/j.xcrm.2023.101324](https://doi.org/10.1016/j.xcrm.2023.101324)
- **Timing de nutrientes (ISSN):** Kerksick CM et al. (2018). *J Int Soc Sports Nutr*. [DOI:10.1186/s12970-018-0242-y](https://doi.org/10.1186/s12970-018-0242-y)
- **Terapia incretínica (GLP-1) + treino resistido:** Eisa AF et al. (2026). *Diabetes Obes Metab*. [DOI:10.1111/dom.70666](https://doi.org/10.1111/dom.70666)
