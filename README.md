# Playwright Tracker

A simple tool to use Playwright Codegen for tracking user interactions on websites.

## Setup

1. Install dependencies:
```bash
poetry install
```

2. Install Playwright browsers:
```bash
poetry run playwright install
```

## Usage

### Basic Codegen
```bash
poetry run playwright codegen https://example.com
```

### Using the wrapper script
```bash
poetry run track-website https://example.com
```

This will open a browser where you can interact with the website, and Playwright will generate the corresponding automation code.

## Features

- Simple Poetry-based dependency management
- Playwright Codegen integration
- Easy-to-use wrapper script
- Tracks user interactions and generates automation code
