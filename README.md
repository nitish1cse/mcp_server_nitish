# MCP Server Nitish

A Model Context Protocol (MCP) server implementation for cryptocurrency price queries.

## Overview

This project implements a Crypto MCP server using FastMCP that provides tools to fetch real-time cryptocurrency prices. It integrates with the CoinGecko API to retrieve current cryptocurrency prices in Indian Rupees (INR).

## Features

- **Cryptocurrency Price Tool**: Fetch current prices of cryptocurrencies (e.g., Bitcoin, Ethereum) in INR
- **FastMCP Framework**: Built using the efficient FastMCP implementation
- **RESTful API Integration**: Uses CoinGecko's free API for real-time price data

## Project Structure

```
src/
├── __init__.py
└── mcpserver/
    ├── __init__.py
    ├── __main__.py
    └── deployement.py
```

## Installation

Install the package and its dependencies:

```bash
pip install -e .
```

### Dependencies

- Python >= 3.11
- mcp[cli] >= 1.26.0
- requests >= 2.32.5

## Usage

### Local Development

Run the MCP server locally:

```bash
python -m mcpserver
```

Or using the console script:

```bash
mcp-server
```

### Using uvx (Recommended)

Run the server directly from GitHub without installation:

```bash
uvx --from git+https://github.com/nitish1cse/mcp_server_nitish.git mcp-server
```

## Available Tools

### get_crypto_price

Retrieves the current price of a cryptocurrency in Indian Rupees.

**Parameters:**
- `crypto` (str): Symbol of cryptocurrency (e.g., 'bitcoin', 'ethereum')

**Returns:**
- Price in INR or error message if price is not found

**Example:**
```python
get_crypto_price("bitcoin")  # Returns: "The price of bitcoin is ₹XXXXX INR"
```

## Configuration

The server is configured in `src/mcpserver/deployement.py` using FastMCP with the name "Crypto".

## License

This project is licensed under the MIT License.
