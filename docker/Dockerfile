FROM python:3.10-slim
WORKDIR /workspace

ENV PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/opt/eole

# 下载并解压 EOLE 0.2.0 源码
RUN python - <<'PY'
import io, os, zipfile, urllib.request, shutil
url = "https://github.com/eole-nlp/eole/archive/refs/tags/0.2.0.zip"
data = urllib.request.urlopen(url).read()
z = zipfile.ZipFile(io.BytesIO(data))
z.extractall("/opt")
src = "/opt/eole-0.2.0"
dst = "/opt/eole"
if os.path.exists(dst):
    shutil.rmtree(dst)
os.rename(src, dst)
print("EOLE source at", dst)
PY

# 先装 torch（CPU 版）
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# 装运行时依赖（你自己整理的最小清单）
COPY docker/requirements-runtime.txt /workspace/requirements-runtime.txt
RUN pip install --no-cache-dir -r /workspace/requirements-runtime.txt

COPY scripts/run_translate.py /workspace/scripts/run_translate.py
ENTRYPOINT ["python", "/workspace/scripts/run_translate.py"]
