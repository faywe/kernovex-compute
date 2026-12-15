# Modified by Kernovex: removed upstream remote provisioning implementation.
# Original source: see PROVENANCE.md.
class Setup:
    def __init__(self, *args, **kwargs):
        raise RuntimeError("Remote provisioning is disabled; see SECURITY.md")
