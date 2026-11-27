#!/bin/bash
# Displays all HTTP methods the server accepts for a URL
curl -s -i -X OPTIONS "$1" | grep -i "^Allow:" | cut -d " " -f 2-
