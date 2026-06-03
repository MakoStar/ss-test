#!/usr/bin/env python3
from network.fetcher.resource_fetcher import ResourceFetcher

def main():
    resource_fetcher = ResourceFetcher()
    resource_fetcher.process_regions()

if __name__ == "__main__":
    main()
