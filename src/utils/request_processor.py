"""
Request processing system using Queue.

This module simulates a service center that receives and processes requests.
"""

import queue
import uuid
from typing import Optional


class RequestProcessor:
    """
    A service center request processing system using Queue.
    
    This class manages a queue of requests, allowing generation of new requests
    and processing of existing ones in FIFO order.
    """
    
    def __init__(self):
        """Initialize the request processor with an empty queue."""
        self.request_queue = queue.Queue()
        
    def generate_request(self) -> dict:
        """
        Generate a new request and add it to the queue.
        
        Returns:
            A dictionary containing the request details with unique ID
        """
        request_id = str(uuid.uuid4())[:8]
        request = {
            'id': request_id,
            'status': 'pending'
        }
        self.request_queue.put(request)
        print(f"Request {request_id} generated and added to queue")
        return request
        
    def process_request(self) -> Optional[dict]:
        """
        Process a request by removing it from the queue.
        
        Returns:
            The processed request dictionary, or None if queue is empty
        """
        if not self.request_queue.empty():
            request = self.request_queue.get()
            request['status'] = 'processed'
            print(f"Request {request['id']} processed")
            return request
        else:
            print("Queue is empty, no requests to process")
            return None
            
    def get_queue_size(self) -> int:
        """
        Get the current size of the request queue.
        
        Returns:
            Number of requests in the queue
        """
        return self.request_queue.qsize()


def main():
    """
    Main program loop for the request processing system.
    
    Continuously generates and processes requests until user exits.
    """
    processor = RequestProcessor()
    
    print("Request Processing System")
    print("Commands: 'generate' - create new request, 'process' - process request, 'exit' - quit")
    print()
    
    while True:
        command = input("Enter command: ").strip().lower()
        
        if command == 'exit':
            print("Exiting program...")
            break
        elif command == 'generate':
            processor.generate_request()
            print(f"Queue size: {processor.get_queue_size()}\n")
        elif command == 'process':
            processor.process_request()
            print(f"Queue size: {processor.get_queue_size()}\n")
        else:
            print("Unknown command. Use 'generate', 'process', or 'exit'\n")


if __name__ == "__main__":
    main()
