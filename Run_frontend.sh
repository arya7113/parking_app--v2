#!/bin/bash

echo "Starting frontend..."

cd frontend || exit
npm install
npm run dev
