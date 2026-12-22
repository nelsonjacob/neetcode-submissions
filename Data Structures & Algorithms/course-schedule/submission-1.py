from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        

        NOT_CONSIDERED, VISITING, VISITED = 0, 1, 2
        prereqs = defaultdict(list)
        course_state = [NOT_CONSIDERED] * numCourses

        for course, prereq in prerequisites:
            prereqs[course].append(prereq)


        def can_complete(course):
            if course_state[course] == VISITED:
                return True
            if course_state[course] == VISITING:
               return False
            
            course_state[course] = VISITING

            for prereq in prereqs[course]:
                if not can_complete(prereq):
                    return False

            course_state[course] = VISITED

            return True

        for course_num in range(numCourses):
            if not can_complete(course_num):
                return False
            
        return True



