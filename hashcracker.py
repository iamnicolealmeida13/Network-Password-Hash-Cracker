#!/usr/bin/env python3

"""
Script to crack SHA-256 and SHA-512 crypt hashes ($5$ and $6$)
WARNING: Use only on devices you own or have authorization!
Educational purposes only.
"""

import crypt 
import time, string, hashlib
from itertools import product


def indentify