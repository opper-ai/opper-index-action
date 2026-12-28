"""This action is retired.

It stored a repository's files in an Opper knowledge base (index) and wrote
their metadata with the Call API. Opper retired the Call API on 2026-11-01 and
shut down knowledge bases on 2026-11-15, deleting the stored documents, so
there is nothing left for the action to do. It now fails at once, without any
request to Opper, with a message that says what happened and what to do.
"""

import sys

TITLE = "opper-index-action is retired"

MESSAGE = (
    "This action no longer works. It stored your files in an Opper knowledge "
    "base (index), and Opper shut down knowledge bases on 2026-11-15. The "
    "Call API it also used was retired on 2026-11-01. There is no hosted "
    "replacement for knowledge bases, so remove this step from your workflow. "
    "To search your documents, keep them in a store of your own and use "
    "Opper's embeddings "
    "(https://docs.opper.ai/v3-api-reference/compatibility/create-embeddings) "
    "and rerank (https://docs.opper.ai/build/gateway/rerank) endpoints. "
    "Questions: support@opper.ai"
)


def main() -> int:
    # A workflow command, so GitHub shows the message as an error annotation
    # on the run. It must stay on one line.
    print(f"::error title={TITLE}::{MESSAGE}", flush=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
