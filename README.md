# Privus Formatus Windows

Unsupported design scaffold for Core API 1. No installer, UI, local runtime, credential access or model files are provided. Runtime dependency inventory is empty. Run `python3 -B -m unittest discover -s tests -v` with Python 3.11+ to verify fail-closed discovery.

The future adapter should implement Core discovery, training and inference with local PyTorch, reporting CUDA only after native validation. Use Windows Credential Manager for private credentials. Deny network by default, reject unapproved inputs, and keep privileged device operations outside the model. Gate support on an offline installer, GPU and CPU memory tests, a measured training artifact, held-out comparisons and export reload. No Enterprise enrollment is required.
