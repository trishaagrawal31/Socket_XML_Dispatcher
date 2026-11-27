#!/bin/bash

sleep 10
free -m | awk 'NR==2 {print $7}'
