from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        prereqs = defaultdict(list)
        course_completable = [0] * numCourses

        for course, prereq in prerequisites:
            prereqs[course].append(prereq)


        def can_complete(course):
            if course_completable[course] == 2:
                return True
            if course_completable[course] == 1:
               return False
            
            course_completable[course] = 1

            for prereq in prereqs[course]:
                if not can_complete(prereq):
                    return False

            course_completable[course] = 2

            return True

            


        for course_num in range(numCourses):
            if not can_complete(course_num):
                return False
            
        return True



