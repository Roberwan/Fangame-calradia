name: Compilar APK Calradia
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-22.04
    container:
      image: kivy/buildozer:latest
      options: --user root
    steps:
      - uses: actions/checkout@v4
      - name: Caché de Buildozer
        uses: actions/cache@v4
        with:
          path: .buildozer
          key: buildozer-${{ runner.os }}-v1
      - name: Fijar build-tools 34.0.0 y compilar APK
        run: |
          python3 -c "import re, buildozer.targets.android as a; p=a.__file__; t=open(p).read(); t=re.sub(r'build-tools;\{[^}]+\}', 'build-tools;34.0.0', t); open(p,'w').write(t)"
          buildozer -v android debug
      - name: Subir APK generado
        uses: actions/upload-artifact@v4
        with:
          name: Calradia-APK
          path: bin/*.apk
