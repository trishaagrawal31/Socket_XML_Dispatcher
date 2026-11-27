#!/bin/bash

sleep 10
dpkg-query -f '${binary:Package}\n' -W | wc -l
