from flamapy.core.manifest import OperationCapability, PluginManifest
from flamapy.core.models.language_level import LanguageLevel, MajorLevel, MinorLevel

# Approximate counting (ApproxMC) and almost-uniform sampling (UniGen): never chosen by the
# planner unless the caller allows approximate results. Since 2.9 both operations pre-check
# satisfiability (pyunigen segfaults on UNSAT input) and short-circuit void models.
# Costs are estimated milliseconds from the 2026-12-20 calibration: 1,597 models (the SoSyM
# benchmark corpus plus betty synthetic models, 3-18,616 features) on Linux, 300 s cap per step.
# Each value is the 90th percentile of its size bin, counting a failure as the cap, and never
# decreases with the size; the failure curves give the share of the bin that did not finish.
MANIFEST = PluginManifest(
    name='sharpsat',
    calibration='2026-12-20',
    extension='sharpsat',
    supported_level=LanguageLevel(MajorLevel.BOOLEAN, {MinorLevel.GROUP_CARDINALITY}),
    max_features=2000,
    transformation_cost_curve=((50, 1), (100, 2), (200, 4), (500, 22), (1000, 100),
                               (2000, 300000)),
    transformation_failure_curve=((1000, 0.0), (2000, 0.98)),
    operations={
        'configurations_number': OperationCapability(
            exact=False,
            cost_curve=((25, 6), (50, 20), (100, 55), (200, 580), (1000, 300000)),
            failure_curve=((200, 0.0), (500, 0.5), (1000, 0.72))),
        'sampling': OperationCapability(
            exact=False,
            cost_curve=((25, 10), (50, 37), (100, 120), (200, 1400), (1000, 300000)),
            failure_curve=((200, 0.0), (500, 0.53), (1000, 0.72))),
    },
)
