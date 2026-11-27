#!/bin/bash
# Sends a GET request with X-HolbertonSchool-User-Id: 98 header
curl -s -X GET -H "X-HolbertonSchool-User-Id: 98" "$1"
