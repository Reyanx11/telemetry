from fastapi import FastAPI,HTTPException
import time
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor,BatchSpanProcessor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
# from exporter import ShortExporter
from opentelemetry.sdk.resources import Resource


from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

resource = Resource(attributes={
    "service.name": "fastapi-app"
})

trace.set_tracer_provider(TracerProvider(resource=resource))

otlp_exporter = OTLPSpanExporter(
    endpoint="http://localhost:4318/v1/traces"
)

provider = trace.get_tracer_provider()
trace.get_tracer_provider().add_span_processor(
    BatchSpanProcessor(otlp_exporter)
)

app = FastAPI()
tracer = trace.get_tracer(__name__)

FastAPIInstrumentor.instrument_app(app)

test_db = []

@app.get("/")
def base():
    with tracer.start_as_current_span("step 1"):
        time.sleep(0.1)
    with tracer.start_as_current_span("step 2"):
        time.sleep(0.3)
    return {"testing": "success"}

@app.post("/Name")
def name(name:str):
    with tracer.start_as_current_span("user.create")as span:

        if name in test_db:
            span.record_exception(Exception("error.message","User already exits"))
            span.set_attribute("error",True)

            raise HTTPException(status_code=400,detail="user already exits")
        
        with tracer.start_as_current_span("db.insert")as insert_span:
            try:
                if name == "fail":
                    raise Exception("Failed to insert in db")
                
                test_db.append(name)
            except Exception as e:
                insert_span.record_exception(e)
                insert_span.set_attribute("error",True)
                raise HTTPException(status_code=500, detail= "failed to insert in db")

        span.set_attribute("user.name",name)

        output = f'Hi {name} welcome'
        return {"name":output}