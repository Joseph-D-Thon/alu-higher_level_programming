#!/bin/bash
# Displays the body of a 200 response from a URL
curl -s -L -f "$1" 2>/dev/null
