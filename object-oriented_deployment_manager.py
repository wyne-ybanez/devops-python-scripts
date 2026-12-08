class Deployment:
    """
    Manages the state and version history of a software deployment.
    """

    def __init__(self, service_name: str, environment: str):
        self.version_history = []
        self.service_name = service_name
        self.environment = environment
        self.current_version = None
        self.status = 'pending'

    def deploy(self, new_version: str):
         # Only save the old version if there is one. 
         # The first deploy has nothing to keep.
        if self.current_version is not None:
            self.version_history.append(self.current_version)
                    
        self.current_version = new_version
        self.status = 'deployed'

    def rollback(self) -> bool:
         # No earlier version to go back to
        if not self.version_history:
            return False
        
        self.current_version = self.version_history.pop()
        self.status = 'rolled_back'
        return True

    def check_status(self) -> dict:
        return {
            'service_name': self.service_name,
            'environment': self.environment,
            'status': self.status,
            'version': self.current_version
        }
