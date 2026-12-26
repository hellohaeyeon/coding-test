def solution(mats, park):
    #한개 좌표에서 매트를 놓을 수 있는지를 알려주는 함수
    def mat_check(park, size, location):
        row, col = location
        row_len, col_len = (len(park), len(park[row]))
        row_remain = row_len - row
        col_remain = col_len - col
        #좌표와 매트 비교
        if row_remain < size or col_remain < size:
            return False
        else:
            for r in range(row, row + size):
                #리스트 특정
                park_line = park[r][col:col+size]
                #'-1' 말고 다른 요소가 있는지 확인
                park_set = set(park_line)
                if len(park_set) == 1 and '-1' in park_set:
                    continue
                else:
                    return False
        return True
    #좌표를 순회하면서 매트 깔기
    park_row = len(park)
    park_col = len(park[0])
    for m in sorted(mats, reverse=True):
        for r in range(park_row):
            for c in range(park_col):
                input_location = (r,c)
                if mat_check(park, m, input_location):
                    return m
    return -1