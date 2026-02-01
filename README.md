# File Integrity Checker (Hash Based)

This project is a simple Python script that helps detect whether a file has been changed or not.

The idea is to generate a hash of a file and compare it later to see if the file content is still the same.

## Behind the idea
In real systems, attackers often modify important files.
Security tools use file integrity monitoring to detect such changes.
This script demonstrates that concept in a very basic and practical way.

## How this script works
- It creates a baseline hash of a file
- Stores the hash securely
- On the next run, it compares the current hash with the saved one
- If hashes don’t match, it raises an alert

## Simple example
First run:

## Baseline Hash created
After file modification:

## File has been Modified

## Why this is important
- Detects unauthorized file changes
- Useful in malware detection
- Core concept behind HIDS tools

## Environment
- OS: Kali Linux
- Language: Python 3

## What I learned
This project helped me understand how cryptographic hashes work and how they are used in real-world security monitoring systems.
