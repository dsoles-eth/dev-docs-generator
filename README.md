# DevDocs Generator

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![GitHub stars](https://img.shields.io/github/stars/placeholder/dev-docs-generator.svg)

**DevDocs Generator** is an intelligent command-line interface (CLI) tool designed to automate the creation and maintenance of project documentation. By analyzing source code syntax trees and extracting context from docstrings, it synchronizes high-quality Markdown documentation directly with your repository, reducing manual overhead for software engineers and technical writers.

## Features

- **Automated Extraction**: Parses Python syntax trees using `ast` to identify functions, classes, and dependencies accurately.
- **Contextual Knowledge Graph**: Builds a relational map of documentation by extracting inline comments and docstrings.
- **AI-Powered Refinement**: Leverages local LLMs via the `ai_polisher` module to enhance clarity, tone, and readability of generated content.
- **Customizable Templates**: Use the `template_manager` to adapt output formatting for different project types (e.g., REST APIs, Internal Libraries).
- **Git Synchronization**: Automatically commits changes and initiates pull requests via `git_integration` hooks.
- **Modern Rendering**: Formats output using `markdown-it` principles for consistent, clean Markdown structure.

## Installation

```bash
pip install dev-docs-generator
```

*Note: Requires Python 3.8 or higher.*

## Quick Start

The quickest way to generate documentation for a new project is to run the `init` command followed by `generate`.

```bash
# Initialize the documentation workflow for the current directory
dev-docs init --project "My Awesome Library"

# Generate documentation for the ./src directory
dev-docs generate ./src --output ./docs --ai-enable

# View the generated README.md
cat ./docs/README.md
```

## Usage

### Generate Documentation

```bash
dev-docs generate [PATH] --output [DIRECTORY]
```

*   `PATH`: Source code directory to scan.
*   `--output`: Destination folder for generated Markdown files.

### Configure AI Polishing

To enable the local LLM for text refinement:

```bash
dev-docs generate ./src --output ./docs --ai-mode enhanced --api-key $LOCAL_LLM_KEY
```