class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        t=0
        q=deque(range(len(tickets)))
        while tickets[k]>0:
            tickets[q[0]]-=1
            r=q.popleft()
            t+=1
            if tickets[r]>0:
                q.append(r)
        return t
                