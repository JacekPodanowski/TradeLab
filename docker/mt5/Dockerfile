# TradeLab slim MT5 image: headless MetaTrader 5 under 64-bit-only Wine + gRPC bridge.
#
# Compared with the full image (~10 GB) it drops: the web desktop (KasmVNC), audio/video/graphics
# drivers, 32-bit Wine, Mono, Gecko and a second Python. What stays:
#   Xvfb (invisible display) - Wine 10.0 amd64 - Windows Python 3.12 (embeddable) + MetaTrader5,
#   grpcio, protobuf, numpy, orjson - the mt5linux gRPC bridge (docker/mt5/bridge, MIT).
# The Wine prefix and the MT5 terminal live in the /config volume and are installed on first boot,
# so MT5's own auto-updates persist between restarts.
FROM debian:bookworm-slim

ARG WINE_VERSION=10.0.0.0~bookworm-1
ARG PYTHON_VERSION=3.12.8
ARG MT5_PYPI_VERSION=5.0.5735
ARG GRPCIO_VERSION=1.76.0
ARG PROTOBUF_VERSION=6.31.1
ARG NUMPY_VERSION=1.26.4

ENV DEBIAN_FRONTEND=noninteractive \
    PATH=/opt/wine-stable/bin:$PATH \
    WINEARCH=win64 \
    WINEDEBUG=-all \
    WINEDLLOVERRIDES="mscoree,mshtml=" \
    WINPYTHON=/opt/winpython

# Wine 10.0 (NOT 11: Wine 11 trips MetaTrader's anti-debugger check), 64-bit only: the amd64
# package + wineserver/wine.inf from wine-stable, extracted without its dependency on the
# 32-bit i386 half. `wine` is linked to the 64-bit loader `wine64`.
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates wget unzip procps xvfb xauth fonts-liberation socat \
 && mkdir -pm755 /etc/apt/keyrings \
 && wget -q -O /etc/apt/keyrings/winehq-archive.key https://dl.winehq.org/wine-builds/winehq.key \
 && wget -qNP /etc/apt/sources.list.d/ https://dl.winehq.org/wine-builds/debian/dists/bookworm/winehq-bookworm.sources \
 && apt-get update \
 && apt-get install -y --no-install-recommends "wine-stable-amd64=${WINE_VERSION}" \
 && cd /tmp && apt-get download "wine-stable=${WINE_VERSION}" \
 && dpkg -x wine-stable_*.deb / \
 && ln -sf wine64 /opt/wine-stable/bin/wine \
 && /opt/wine-stable/bin/wine --version \
 && rm -rf /tmp/*.deb /var/lib/apt/lists/* /opt/wine-stable/share/man /usr/share/doc/*

# Windows Python (embeddable zip: no installer needed) + bridge packages.
# Runs Wine once at build time with a throwaway prefix; Python itself lives outside the prefix
# (Z:\opt\winpython) so it is part of the image, not the volume.
RUN mkdir -p "${WINPYTHON}" && cd /tmp \
 && wget -q "https://www.python.org/ftp/python/${PYTHON_VERSION}/python-${PYTHON_VERSION}-embed-amd64.zip" \
 && unzip -q "python-${PYTHON_VERSION}-embed-amd64.zip" -d "${WINPYTHON}" \
 && PTH=$(ls "${WINPYTHON}"/python3*._pth) \
 && printf 'Lib\\site-packages\nimport site\n' >> "${PTH}" && sed -i 's/^#import site/import site/' "${PTH}" \
 && wget -q https://bootstrap.pypa.io/get-pip.py \
 && export WINEPREFIX=/tmp/buildprefix \
 && xvfb-run -a wine "${WINPYTHON}/python.exe" get-pip.py --no-warn-script-location -q \
 && xvfb-run -a wine "${WINPYTHON}/python.exe" -m pip install --no-cache-dir --no-warn-script-location -q --only-binary :all: \
        "MetaTrader5==${MT5_PYPI_VERSION}" "grpcio==${GRPCIO_VERSION}" "protobuf>=${PROTOBUF_VERSION},<7" \
        "numpy==${NUMPY_VERSION}" "orjson>=3.9,<4" \
 && wineserver -k || true \
 && rm -rf /tmp/buildprefix /tmp/*.zip /tmp/get-pip.py /root/.cache \
 && find "${WINPYTHON}" -name "__pycache__" -prune -exec rm -rf {} + \
 && test -f "${WINPYTHON}/Lib/site-packages/MetaTrader5/__init__.py"

COPY bridge/ ${WINPYTHON}/Lib/site-packages/mt5linux/
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

VOLUME /config
EXPOSE 8001
HEALTHCHECK --interval=30s --timeout=10s --start-period=900s --retries=3 \
    CMD bash -c 'echo > /dev/tcp/::1/8002' || exit 1
ENTRYPOINT ["/entrypoint.sh"]
