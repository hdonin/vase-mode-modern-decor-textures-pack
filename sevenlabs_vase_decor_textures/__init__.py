"""
SevenLabs 3D — Vase Mode & Modern Decor Textures Pack v1.0.0
36 seamless 2048x2048 (2K) FDM-tuned heightmap textures for OrcaSlicer 2.5+ Resource Textures.
100% offline, zero external dependencies, Low-risk.
"""
import os

try:
    import orca
except ImportError:
    orca = None

PLUGIN_NAME = "Vase Mode & Modern Decor Textures Pack"
PLUGIN_VERSION = "1.0.0"
PLUGIN_AUTHOR = "sevenlabs3d"

_ResTexBase = (
    orca.resource_texture.ResourceTexturePluginCapabilityBase
    if (orca and hasattr(orca, "resource_texture") and hasattr(orca.resource_texture, "ResourceTexturePluginCapabilityBase"))
    else object
)
_PluginBase = orca.base if (orca and hasattr(orca, "base")) else object


class VaseDecorTexturesCapability(_ResTexBase):
    def get_name(self) -> str:
        return PLUGIN_NAME

    def get_texture_dir(self) -> str:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures")


if orca and hasattr(orca, "plugin") and hasattr(orca, "base"):
    @orca.plugin
    class SevenLabsVaseDecorTexturesPlugin(_PluginBase):
        def register_capabilities(self) -> None:
            orca.register_capability(VaseDecorTexturesCapability)
