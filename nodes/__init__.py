"""V2 兼容导出：旧版 ComfyUI 通过 NODE_CLASS_MAPPINGS 加载节点。

新增节点时，除了在 ``get_node_list`` 里注册，也记得在这里补一行映射。
"""

from .image_editor import AstralImageLoadEditor
from .resolution import AstralResolutionSelector

NODE_CLASS_MAPPINGS = {
    "ImageLoadEditor": AstralImageLoadEditor,
    "Resolution Select Latent": AstralResolutionSelector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ImageLoadEditor": "Load Image & Edit",
    "Resolution Select Latent": "Resolution Select Latent",
}
