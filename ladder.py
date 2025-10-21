from collections import deque
def ladder(begin,end,words):
    words=set(words); q=deque([(begin,1)])
    while q:
        w,l=q.popleft()
        if w==end: return l
        for i in range(len(w)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                nxt=w[:i]+c+w[i+1:]
                if nxt in words: words.remove(nxt); q.append((nxt,l+1))
    return 0
