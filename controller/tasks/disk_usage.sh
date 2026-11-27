#!/bin/bash

sleep 10
df -h / | awk 'NR==2 {print $5}'
