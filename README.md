# lab7-monitoring

Лабораторна робота № 7 «Моніторинг, логування та аналітика. GitOps», курс «Основи DevOps», АнД-41, варіант 10.

| Каталог | Зміст |
|---|---|
| `part1-monitoring/` | базовий стек: Prometheus, Grafana, Node Exporter |
| `part2-alerts/` | розширений стек: правила HighCPU і HighMemory, дашборд Grafana (CPU, пам'ять, диск) |
| `part3-tracing/` | застосунок з OpenTelemetry: експортер Jaeger (UDP 6831) і OTLP (HTTP 4318) |
| `part4-logging/` | Loki, Promtail, Grafana |
| `part5-gitops/` | застосунки Argo CD: з прикладів Argo і з цього репозиторію |
| `docs/` | діаграми прецедентів і розгортання TaxiLive, презентація проєкту |
| `docker-compose.local.yml` | доповнення для локального перегляду Grafana без входу |

## Запуск

Стеки використовують однакові порти (3000, 9090), тому запускаються по черзі.

```bash
cd part1-monitoring && docker compose up -d       # http://localhost:9090/targets
docker compose down

cd ../part2-alerts && cp .env.example .env         # задати GRAFANA_PASSWORD
docker compose up -d                               # http://localhost:9090/alerts, http://localhost:3000
docker compose down -v

docker run -d --name jaeger -p 16686:16686 -p 6831:6831/udp -p 4318:4318 jaegertracing/all-in-one:1.57
pip install -r ../part3-tracing/requirements.txt && python ../part3-tracing/app.py
docker rm -f jaeger

cd ../part4-logging && docker compose up -d        # Grafana -> Explore -> {job="varlogs"} |= "error"
docker compose down
```

Jaeger закріплено на 1.57: у `latest` (1.76) уже немає агента з портом UDP 6831, на який надсилає дані
експортер з методички. Для нових версій Jaeger призначено `app_otlp.py`.

```bash
kubectl create namespace argocd
kubectl apply -n argocd --server-side -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl apply -f part5-gitops/application-own.yaml
```

Паролі не зберігаються в Git: `.env` виключено, у репозиторії є лише `.env.example`.
