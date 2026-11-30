class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
        Tak naprawdę możemy o tym myśleć jak o znalezieniu największego podzbioru non-overlapping.

        Sortujemy przedziały po początku.

        Załóżmy, że mamy policzony wynik dla n przedziałów
        Niech ostatni przedział w największym możliwym non-overlaping podzbiorze
        n pierwszych przedziałów będzie (a, b)
        
        Weźmy n+1-szy przedział, niech będzie on (c, d).
        Wiemy, że c >= a, ponieważ je posortowaliśmy.
    
        Jeżeli c >= b to mozemy wydluzyc nasz podzbior.
        Jeżeli a < c < b, to możemy zamienić (a, b) na (c, d) bez utraty rrozmiaru podzbioru.
        No ale, jeżeli d < b, to lepiej je wybrać, bo potencjalnie będziemy mieli większy wybór w przyszłości.

        Pojawienie się nowego przedziału nie ma też wpływu na poprzednie, bo żeby je wstawić w środek
        musielibyśmy usunąć więcej niż 1 przedział więc się nie opłaca. (MID uzasadnienie że greedy działa).
        """
        intervals.sort() 

        result = 0
        prevEnd = float("-inf")

        for start, end in intervals:
            if start >= prevEnd:
                prevEnd = end
            else:
                result += 1
                prevEnd = min(end, prevEnd)

        return result