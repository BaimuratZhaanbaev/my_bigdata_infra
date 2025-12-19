class JoinQueries:
    def __init__(self, db):
        self.db = db

    def jobs_with_framework_and_storage(self):
        query = """
        SELECT
            pj.JobID,
            pf.Name AS Framework,
            pf.Mode AS Mode,
            pf.Version AS Version,
            ss.Type AS StorageType,
            ss.Location AS Location,
            pj.ExecutionTime
        FROM ProcessingJobs pj
        JOIN ProcessingFramework pf
            ON pf.FrameworkID = pj.FrameworkID
        JOIN StorageSystem ss
            ON ss.StorageID = pj.StorageID
        ORDER BY pj.ExecutionTime
        """
        return self.db.execute(query)

    def storage_used_in_jobs(self):
        query = """
        SELECT ss.Type AS Storage, pj.ExecutionTime
        FROM ProcessingJobs pj
        JOIN StorageSystem ss
            ON ss.StorageID = pj.StorageID
        """
        return self.db.execute(query)
