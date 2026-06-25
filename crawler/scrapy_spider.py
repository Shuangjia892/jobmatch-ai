class JobSpider:
    name = "jobs"

    def start_requests(self):
        raise NotImplementedError("Add target job board crawling rules here.")
