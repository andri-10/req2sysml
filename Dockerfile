# Req2SysML: Python 3.12 + JDK 21 + OMG SysML v2 Pilot Implementation (downloaded and checksum-verified at build time)
FROM eclipse-temurin:21-jdk-noble

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    REQ2SYSML_PILOT_HOME=/opt/req2sysml/pilot \
    VIRTUAL_ENV=/opt/venv \
    PATH=/opt/venv/bin:$PATH

RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python3-venv ca-certificates \
 && rm -rf /var/lib/apt/lists/* \
 && python3 -m venv /opt/venv

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
COPY prompts ./prompts
COPY java ./java
COPY configs ./configs
RUN pip install --no-cache-dir ".[all]"

# Fetch the parser (EPL-2.0) and pre-compile the bridge so containers start ready.
RUN req2sysml setup-parser

COPY benchmarks ./benchmarks
COPY examples ./examples
COPY docs ./docs

RUN useradd --create-home --uid 10001 req2sysml && chown -R req2sysml /app /opt/req2sysml
USER req2sysml

ENTRYPOINT ["req2sysml"]
CMD ["--help"]
