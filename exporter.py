from opentelemetry.sdk.trace.export import SpanExportResult,SpanExporter

class ShortExporter(SpanExporter):
    def export(self, spans):
        for span in spans:
            name = span.name

            method = span.attributes.get("http.methods","")
            path = span.attributes.get("http.target","")
            status = span.attributes.get("http.status_code","")

            duration = (span.end_time - span.start_time)/1e6

            if method and path:
                print(f"{method} {path} → {status} → {duration:.2f}ms")
            else:
                print(f"{name} → {duration:.2f}ms")
            for key,value in span.attributes.items():
                print(f"{key} = {value}")
        return SpanExportResult.SUCCESS