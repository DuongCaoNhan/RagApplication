#!/bin/bash

# Helper script to manage Azure Cosmos DB Emulator with Docker

case "$1" in
    start)
        echo "Starting Azure Cosmos DB Emulator..."
        docker-compose up -d
        echo "Waiting for emulator to be ready..."
        sleep 30
        echo "Emulator should be ready at https://localhost:8081"
        echo "Note: You may need to configure SSL certificates for the emulator"
        ;;
    stop)
        echo "Stopping Azure Cosmos DB Emulator..."
        docker-compose down
        ;;
    logs)
        echo "Showing emulator logs..."
        docker-compose logs -f cosmos-emulator
        ;;
    status)
        echo "Checking emulator status..."
        docker-compose ps
        ;;
    *)
        echo "Usage: $0 {start|stop|logs|status}"
        echo ""
        echo "Commands:"
        echo "  start  - Start the Azure Cosmos DB Emulator"
        echo "  stop   - Stop the Azure Cosmos DB Emulator"
        echo "  logs   - Show emulator logs"
        echo "  status - Check emulator status"
        echo ""
        echo "After starting, the emulator will be available at:"
        echo "https://localhost:8081"
        exit 1
        ;;
esac
