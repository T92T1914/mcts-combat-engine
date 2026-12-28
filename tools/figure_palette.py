"""Colors for the Obscur editions of figures. They use no hue.

Black, white and gray, from the monochrome tokens of clair-obscur-themes at
4693831b51f2b3fa268d830fd9b977fb70c83e3d. Labels and marker shapes tell series
apart. Clair figures and the site keep the roles in presentation/tokens.json.
"""

OBSCUR_REVISION = "4693831b51f2b3fa268d830fd9b977fb70c83e3d"
OBSCUR = {
    "canvas": "#000000",
    "panel": "#000000",
    "control": "#151515",
    "text": "#ffffff",
    "muted": "#cccccc",
    "divider": "#505050",
    "border": "#999999",
    "accent": "#ffffff",
    "warning": "#ffffff",
}


def figure_roles(tokens, mode):
    return OBSCUR if mode == "obscur" else tokens["themes"][mode]
