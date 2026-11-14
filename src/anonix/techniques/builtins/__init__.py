"""Built-in masking technique implementations."""

from __future__ import annotations

from anonix.techniques.builtins.deep_redact import DeepRedactParams, DeepRedactTechnique
from anonix.techniques.builtins.format_preserve import (
    FormatPreserveParams,
    FormatPreserveTechnique,
)
from anonix.techniques.builtins.generalize import GeneralizeParams, GeneralizeTechnique
from anonix.techniques.builtins.mask_pattern import MaskPatternParams, MaskPatternTechnique
from anonix.techniques.builtins.noise import NoiseParams, NoiseTechnique
from anonix.techniques.builtins.nullify import NullifyParams, NullifyTechnique
from anonix.techniques.builtins.pseudonymize import (
    PseudonymizeParams,
    PseudonymizeTechnique,
)
from anonix.techniques.builtins.redact import RedactParams, RedactTechnique
from anonix.techniques.builtins.suppress import SuppressParams, SuppressTechnique
from anonix.techniques.builtins.synthesize import (
    SynthesizeParams,
    SynthesizeTechnique,
    SyntheticCategory,
)

__all__ = [
    "DeepRedactParams",
    "DeepRedactTechnique",
    "FormatPreserveParams",
    "FormatPreserveTechnique",
    "GeneralizeParams",
    "GeneralizeTechnique",
    "MaskPatternParams",
    "MaskPatternTechnique",
    "NoiseParams",
    "NoiseTechnique",
    "NullifyParams",
    "NullifyTechnique",
    "PseudonymizeParams",
    "PseudonymizeTechnique",
    "RedactParams",
    "RedactTechnique",
    "SuppressParams",
    "SuppressTechnique",
    "SynthesizeParams",
    "SynthesizeTechnique",
    "SyntheticCategory",
]
