import logging

# # Create a logger
# logger = logging.getLogger('my_logger') 
# logger.setLevel(logging.DEBUG)  # Set the logging level 

# # Create a console handler
# console_handler = logging.StreamHandler()   
# console_handler.setLevel(logging.DEBUG)  # Set the logging level for the handler

# #Basic Configuration for logging
# logging.basicConfig(filename='app.log', filemode='w', format='%(name)s - %(levelname)s - %(message)s')

#Context logger 

def logger_with_context():
    logger = logging.getLogger('context_logger')
    logger.setLevel(logging.DEBUG)
    
    file_handler = logging.FileHandler('context_app.log')
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s - %(funcName)s - %(lineno)d')
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    
    def test_func():
        logger.debug('This is a debug message')
        logger.info('This is an info message')
        logger.warning('This is a warning message')
        logger.error('This is an error message')
        logger.critical('This is a critical message')
    
    test_func()

# Test the function
logger_with_context()
