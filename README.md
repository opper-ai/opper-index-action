# Github action to index repository files in Opper

> [!WARNING]
> **This action is retired and no longer works.** It stored your files in an Opper knowledge base (index), and Opper shut down knowledge bases on 15 November 2026, deleting the stored documents. The Call API the action also used was retired on 1 November 2026. The action now fails at once, before any request to Opper, with an error that says so.
>
> There is no hosted replacement for knowledge bases. Remove this action from your workflows. To search your documents, keep them in a store of your own and use Opper's [embeddings](https://docs.opper.ai/v3-api-reference/compatibility/create-embeddings) and [rerank](https://docs.opper.ai/build/gateway/rerank) endpoints. Questions: support@opper.ai.
>
> The rest of this README describes how the action worked before it was retired.

This GitHub Action indexes specified file types in Opper.

## Inputs

- `apikey`: The Opper API key (required)
- `index`: The Opper index name (default: `repo-docs`)
- `folder`: The folder to index (default: `.`)
- `file_types`: JSON array of file extensions to index (default: `.md .mdx .txt`)

## Example Usage

### Basic Usage

```yaml
name: Index Docs in Opper
on:
  push:
    branches: [main]
jobs:
  index-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Index docs in Opper
        uses: opper-ai/opper-index-action@v1.0.0
        with:
          apikey: ${{ secrets.OPPER_API_KEY }}
```

### Custom Folder and Index Name

```yaml
name: Index Docs in Opper
on:
  push:
    branches: [main]
jobs:
  index-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Index docs in Opper
        uses: opper-ai/opper-index-action@v1.0.0
        with:
          folder: 'docs'
          apikey: ${{ secrets.OPPER_API_KEY }}
          index: 'my-custom-index'
```

### Customizing File Types

```yaml
name: Index Docs in Opper
on:
  push:
    branches: [main]
jobs:
  index-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Index docs in Opper
        uses: opper-ai/opper-index-action@v1.0.0
        with:
          apikey: ${{ secrets.OPPER_API_KEY }}
          file_types: '.md .mdx .txt .html .js'
```
