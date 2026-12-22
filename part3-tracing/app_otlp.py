# Доповнення до 3.2: експортер OTLP (HTTP, порт 4318), ім'я сервісу і вкладені спани
import time

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

provider = TracerProvider(resource=Resource.create({"service.name": "lab7-app"}))
provider.add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter(endpoint="http://localhost:4318/v1/traces"))
)
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("lab7")

# Батьківський спан і три дочірні: видно ієрархію, час початку і тривалість
with tracer.start_as_current_span("my-operation") as root:
    root.set_attribute("lab", 7)
    with tracer.start_as_current_span("validate-request"):
        time.sleep(0.02)
    with tracer.start_as_current_span("query-database") as db:
        db.set_attribute("db.system", "postgresql")
        time.sleep(0.12)
    with tracer.start_as_current_span("render-response"):
        time.sleep(0.04)
    print("trace_id", format(root.get_span_context().trace_id, "032x"))

provider.shutdown()  # надіслати всі спани перед завершенням
