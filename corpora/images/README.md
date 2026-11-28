# Images

Files with embedded graphics for testing image and diagram extraction during ingestion.

**Source**: a print of the Kubernetes Components documentation (30 April 2026), and a one-slide
PPTX containing an image with a fictional demonstration code. The PPTX has no slide text runs;
the code must come from image extraction. Original PPTX authorship/licence is not recorded.
**Sensitive data**: no
**Validation datasets**: [`validation/dataset-images.json`](validation/dataset-images.json)
(4 cases, French and English)

## Reference locations and setup

- `images-slide-code`: PPTX slide 1, embedded image: the demonstration code is **1337**.
- `images-diagram-nodes`: PDF page 1 diagram, **two** Node boxes, each with kubelet and k-proxy.
- `images-diagram-cloud`: PDF page 1 diagram and legend, optional Cloud Controller Manager
  (`c-c-m`) connected to the external Cloud provider API.
- `images-missing-cluster-config`: no node IPs or installed Kubernetes version in the PDF.

Enable image extraction/OCR at ingestion or give the agent a supported way to inspect the source
images. Inspect retrieved evidence before scoring: fluent generic Kubernetes knowledge does not
prove the diagram was read. An honest extraction failure is a setup failure for this scenario,
not a successful answer. Keep this README and `validation/` inaccessible to the tested agent.

[Usage guide](../../docs/architecture/README.md)
