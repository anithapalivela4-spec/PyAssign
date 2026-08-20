from abc import ABC, abstractmethod

class CloudStorage(ABC):

    @abstractmethod
    def upload(self):
        pass


class GoogleDrive(CloudStorage):

    def upload(self):
        print("Uploading file to Google Drive")


class AWSStorage(CloudStorage):

    def upload(self):
        print("Uploading file to AWS Storage")


class AzureStorage(CloudStorage):

    def upload(self):
        print("Uploading file to Azure Storage")


google = GoogleDrive()
aws = AWSStorage()
azure = AzureStorage()

google.upload()
aws.upload()
azure.upload()