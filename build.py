import shutil
import zipfile
import yaml
from pathlib import Path
from string import Template
from beet import Context, DataPack, TextFile
from beet.contrib.worldgen import (
    DimensionType,
    WorldgenDensityFunction,
    WorldgenConfiguredCarver,
    WorldgenCarver,
    WorldgenFeature,
    WorldgenConfiguredFeature,
    WorldgenPlacedFeature,
    WorldgenBiome,
    WorldgenNoiseSettings,
    WorldgenMaterialRule,
    WorldgenStructure
)


ROOT = Path(__file__).parent
BUILD = ROOT / "build"
SOURCE = ROOT / "src"
WRAPPER = ROOT / "wrapper"


def beet_default(ctx: Context):

    Overworldify = DataPack(path=SOURCE / "overworldify", extend_namespace=[
        DimensionType,
        WorldgenDensityFunction,
        WorldgenConfiguredCarver,
        WorldgenCarver,
        WorldgenFeature,
        WorldgenConfiguredFeature,
        WorldgenPlacedFeature,
        WorldgenBiome,
        WorldgenNoiseSettings,
        WorldgenMaterialRule,
        WorldgenStructure
    ], extend_extra={"LICENSE": TextFile})
    Overworldify.name = "Overworldify"


    if BUILD.exists():
        shutil.rmtree(BUILD)
    BUILD.mkdir(parents=True, exist_ok=True)


    with open(ROOT / "meta.yaml") as f:
        metadata: dict = yaml.load(f, Loader=yaml.SafeLoader)

    Overworldify.name += f"-{metadata["version"]}"
    Overworldify.save(BUILD)
    Overworldify.save(BUILD, zipped=True)


    with (
        zipfile.ZipFile(BUILD / (Overworldify.name + ".zip"), "r") as datapackbuild,
        zipfile.ZipFile(BUILD / (Overworldify.name + ".jar"), "w", compression=zipfile.ZIP_DEFLATED) as modbuild
        ):

        for item in datapackbuild.infolist():
            modbuild.writestr(item, datapackbuild.read(item.filename))

        for file in WRAPPER.rglob("*"):
            if file.is_file():
                rel_path = file.relative_to(WRAPPER).as_posix()
                template = file.read_text(encoding="utf-8")
                rendered = Template(template).safe_substitute(metadata | {
                    "id": "_".join(Overworldify.name.lower().split("-")[:-1]),
                    "name": " ".join(Overworldify.name.split("-")[:-1]),
                    "description": Overworldify.mcmeta.data["pack"]["description"][0]["text"].replace("*", ""), # TODO: Formatting-wise this is very unsafe
                })
                modbuild.writestr(rel_path, rendered.encode("utf-8"))