"""Read the two live README work registers; history is not another queue."""
import re

WORK_SECTIONS = ("## Ranked gaps", "## Open, not ranked")
HIST_BLOCK = re.compile(r"<!-- history:begin.*?<!-- history:end -->", re.S)


def work_lines(text):
    active = False
    for line in HIST_BLOCK.sub("", text).splitlines():
        if line.startswith("## "):
            active = line.rstrip() in WORK_SECTIONS
        # Keep a non-table separator between adjacent registers.
        if active:
            yield line
