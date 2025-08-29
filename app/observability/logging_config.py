import logging, sys, json, time, requests

LOKI_PUSH_URL = "http://localhost:3100/loki/api/v1/push"

class JsonFormatter(logging.Formatter):
    def format(self, record):
        base = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        
        extra = {k: v for k, v in record.__dict__.items() if k not in ('name','msg','args','levelname','levelno','pathname','filename','module','exc_info','exc_text','stack_info','lineno','funcName','created','msecs','relativeCreated','thread','threadName','processName','process')}
        base.update(extra)
        return json.dumps(base)

class LokiHandler(logging.Handler):
    def __init__(self, url=LOKI_PUSH_URL, labels=None):
        super().__init__()
        self.url = url
        self.labels = labels or {"app":"task-manager"}

    def emit(self, record):
        try:
            log_line = self.format(record)
            ts_nano = str(int(time.time() * 1e9))
            payload = {
                "streams": [
                    {
                        "stream": self.labels,
                        "values": [[ts_nano, log_line]]
                    }
                ]
            }
            
            requests.post(self.url, json=payload, timeout=0.5)
        except Exception:
            pass

def setup_logging():
    root = logging.getLogger()
    root.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    root.addHandler(handler)

    loki = LokiHandler()
    loki.setFormatter(JsonFormatter())
    root.addHandler(loki)

    logging.getLogger("uvicorn").handlers = root.handlers  
    return logging.getLogger("task-manager")
