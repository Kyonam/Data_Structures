"""
배열 기반 연결 리스트(Array-based Linked List) 구현
Node 객체 없이 일반 배열(리스트)만을 사용하여 연결 리스트를 구현
메모리 풀 방식으로 노드를 관리
"""


class ArrayBasedLinkedList:
    """
    배열을 사용한 연결 리스트 구현

    구조:
    - data: 실제 데이터를 저장하는 배열
    - next: 다음 노드의 인덱스를 저장하는 배열
    - head: 첫 번째 노드의 인덱스
    - free_head: 사용 가능한 첫 번째 슬롯의 인덱스
    """

    def __init__(self, capacity=100):
        """
        배열 기반 연결 리스트 초기화

        Args:
            capacity: 최대 저장 가능한 노드 개수
        """
        self.capacity = capacity
        self.data = [None] * capacity  # 데이터 저장 배열
        self.next = [-1] * capacity    # 다음 노드 인덱스 배열 (-1은 NULL을 의미)
        self.head = -1                 # 리스트의 시작 인덱스
        self._size = 0

        # Free list 초기화: 사용 가능한 인덱스들을 연결
        # 0 -> 1 -> 2 -> ... -> capacity-1 -> -1
        for i in range(capacity - 1):
            self.next[i] = i + 1
        self.next[capacity - 1] = -1
        self.free_head = 0  # 사용 가능한 첫 번째 슬롯

    def _allocate_node(self):
        """
        새로운 노드를 위한 인덱스 할당

        Returns:
            int: 할당된 인덱스

        Raises:
            OverflowError: 리스트가 가득 찬 경우
        """
        if self.free_head == -1:
            raise OverflowError("리스트가 가득 찼습니다")

        # free list에서 노드 가져오기
        index = self.free_head
        self.free_head = self.next[index]
        return index

    def _free_node(self, index):
        """
        노드를 free list로 반환

        Args:
            index: 반환할 노드의 인덱스
        """
        # free list의 맨 앞에 추가
        self.next[index] = self.free_head
        self.free_head = index
        self.data[index] = None  # 데이터 정리

    def is_empty(self):
        """
        리스트가 비어있는지 확인

        Returns:
            bool: 비어있으면 True, 아니면 False
        """
        return self.head == -1

    def append(self, data):
        """
        리스트 끝에 새로운 데이터 추가

        Args:
            data: 추가할 데이터
        """
        new_index = self._allocate_node()
        self.data[new_index] = data
        self.next[new_index] = -1

        if self.is_empty():
            self.head = new_index
        else:
            # 마지막 노드 찾기
            current = self.head
            while self.next[current] != -1:
                current = self.next[current]
            self.next[current] = new_index

        self._size += 1

    def prepend(self, data):
        """
        리스트 맨 앞에 새로운 데이터 추가

        Args:
            data: 추가할 데이터
        """
        new_index = self._allocate_node()
        self.data[new_index] = data
        self.next[new_index] = self.head
        self.head = new_index
        self._size += 1

    def insert(self, data, position):
        """
        특정 위치에 데이터 삽입

        Args:
            data: 삽입할 데이터
            position: 삽입할 위치 (0부터 시작)

        Raises:
            IndexError: 위치가 유효하지 않을 경우
        """
        if position < 0 or position > self._size:
            raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

        if position == 0:
            self.prepend(data)
            return

        new_index = self._allocate_node()
        self.data[new_index] = data

        # position-1 위치까지 이동
        current = self.head
        for _ in range(position - 1):
            current = self.next[current]

        # 삽입
        self.next[new_index] = self.next[current]
        self.next[current] = new_index
        self._size += 1

    def delete(self, data):
        """
        첫 번째로 발견된 data 값을 가진 노드 삭제

        Args:
            data: 삭제할 데이터

        Returns:
            bool: 삭제 성공 시 True, 실패 시 False
        """
        if self.is_empty():
            return False

        # 첫 번째 노드가 삭제 대상인 경우
        if self.data[self.head] == data:
            old_head = self.head
            self.head = self.next[self.head]
            self._free_node(old_head)
            self._size -= 1
            return True

        # 나머지 노드 검색
        current = self.head
        while self.next[current] != -1:
            if self.data[self.next[current]] == data:
                to_delete = self.next[current]
                self.next[current] = self.next[to_delete]
                self._free_node(to_delete)
                self._size -= 1
                return True
            current = self.next[current]

        return False

    def delete_at(self, position):
        """
        특정 위치의 노드 삭제

        Args:
            position: 삭제할 위치 (0부터 시작)

        Raises:
            IndexError: 위치가 유효하지 않을 경우
        """
        if position < 0 or position >= self._size:
            raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

        if position == 0:
            old_head = self.head
            self.head = self.next[self.head]
            self._free_node(old_head)
            self._size -= 1
            return

        # position-1 위치까지 이동
        current = self.head
        for _ in range(position - 1):
            current = self.next[current]

        # 삭제
        to_delete = self.next[current]
        self.next[current] = self.next[to_delete]
        self._free_node(to_delete)
        self._size -= 1

    def search(self, data):
        """
        데이터를 가진 노드를 검색

        Args:
            data: 검색할 데이터

        Returns:
            int: 노드의 인덱스, 없으면 -1
        """
        current = self.head
        index = 0

        while current != -1:
            if self.data[current] == data:
                return index
            current = self.next[current]
            index += 1

        return -1

    def get(self, position):
        """
        특정 위치의 데이터 반환

        Args:
            position: 가져올 위치 (0부터 시작)

        Returns:
            데이터 값

        Raises:
            IndexError: 위치가 유효하지 않을 경우
        """
        if position < 0 or position >= self._size:
            raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

        current = self.head
        for _ in range(position):
            current = self.next[current]

        return self.data[current]

    def __len__(self):
        """
        리스트 길이 반환

        Returns:
            int: 리스트의 노드 개수
        """
        return self._size

    def __str__(self):
        """
        리스트를 문자열로 표현

        Returns:
            str: 리스트의 문자열 표현
        """
        if self.is_empty():
            return "[]"

        result = []
        current = self.head
        while current != -1:
            result.append(str(self.data[current]))
            current = self.next[current]

        return "[" + " -> ".join(result) + "]"

    def __repr__(self):
        """리스트의 표현"""
        return f"ArrayBasedLinkedList({str(self)})"

    def __iter__(self):
        """
        리스트를 반복 가능하게 만듦

        Yields:
            노드의 데이터
        """
        current = self.head
        while current != -1:
            yield self.data[current]
            current = self.next[current]

    def reverse(self):
        """리스트를 역순으로 뒤집기"""
        if self.is_empty():
            return

        prev = -1
        current = self.head

        while current != -1:
            next_index = self.next[current]
            self.next[current] = prev
            prev = current
            current = next_index

        self.head = prev

    def clear(self):
        """리스트의 모든 노드 삭제"""
        # 모든 노드를 free list로 반환
        current = self.head
        while current != -1:
            next_index = self.next[current]
            self._free_node(current)
            current = next_index

        self.head = -1
        self._size = 0

    def get_memory_info(self):
        """
        메모리 사용 정보 반환

        Returns:
            dict: 메모리 사용 정보
        """
        free_count = 0
        current = self.free_head
        while current != -1:
            free_count += 1
            current = self.next[current]

        return {
            'capacity': self.capacity,
            'used': self._size,
            'free': free_count,
            'utilization': f"{(self._size / self.capacity) * 100:.1f}%"
        }

    def visualize_structure(self):
        """
        내부 배열 구조를 시각화

        Returns:
            str: 구조 시각화 문자열
        """
        lines = []
        lines.append("=== 내부 배열 구조 ===")
        lines.append(f"Head: {self.head}, Free Head: {self.free_head}")
        lines.append(f"\nIndex | Data    | Next | Status")
        lines.append("-" * 40)

        # 사용 중인 인덱스 찾기
        used_indices = set()
        current = self.head
        while current != -1:
            used_indices.add(current)
            current = self.next[current]

        # 처음 10개만 출력
        for i in range(min(10, self.capacity)):
            data_str = str(self.data[i]) if self.data[i] is not None else "None"
            next_str = str(self.next[i])
            status = "USED" if i in used_indices else "FREE"
            lines.append(f"{i:5} | {data_str:7} | {next_str:4} | {status}")

        if self.capacity > 10:
            lines.append("...")

        return "\n".join(lines)


# 사용 예시
if __name__ == "__main__":
    # 배열 기반 연결 리스트 생성 (용량 20)
    ll = ArrayBasedLinkedList(capacity=20)

    print("=== 배열 기반 연결 리스트 테스트 ===\n")

    # 데이터 추가
    print("1. append로 데이터 추가: 1, 2, 3")
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 맨 앞에 추가
    print("2. prepend로 맨 앞에 0 추가")
    ll.prepend(0)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 중간에 삽입
    print("3. insert로 인덱스 2에 1.5 삽입")
    ll.insert(1.5, 2)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 내부 구조 시각화
    print("4. 내부 배열 구조 확인")
    print(ll.visualize_structure())
    print()

    # 검색
    print("5. search로 1.5 검색")
    index = ll.search(1.5)
    print(f"   위치: {index}\n")

    # 특정 위치 데이터 가져오기
    print("6. get으로 인덱스 2의 데이터 가져오기")
    data = ll.get(2)
    print(f"   데이터: {data}\n")

    # 메모리 정보
    print("7. 메모리 사용 정보")
    mem_info = ll.get_memory_info()
    for key, value in mem_info.items():
        print(f"   {key}: {value}")
    print()

    # 삭제
    print("8. delete로 1.5 삭제")
    ll.delete(1.5)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 반복
    print("9. 리스트 순회 (for loop)")
    print("   ", end="")
    for item in ll:
        print(item, end=" ")
    print("\n")

    # 역순 뒤집기
    print("10. reverse로 리스트 뒤집기")
    ll.reverse()
    print(f"    결과: {ll}\n")

    # 특정 위치 삭제
    print("11. delete_at로 인덱스 1 삭제")
    ll.delete_at(1)
    print(f"    결과: {ll}")
    print(f"    길이: {len(ll)}\n")

    # 비어있는지 확인
    print("12. is_empty 확인")
    print(f"    비어있나요? {ll.is_empty()}\n")

    # 내부 구조 재확인
    print("13. 삭제 후 내부 배열 구조 확인")
    print(ll.visualize_structure())
    print()

    # 메모리 정보 재확인
    print("14. 삭제 후 메모리 사용 정보")
    mem_info = ll.get_memory_info()
    for key, value in mem_info.items():
        print(f"    {key}: {value}")
    print()

    # 모두 삭제
    print("15. clear로 모든 데이터 삭제")
    ll.clear()
    print(f"    결과: {ll}")
    print(f"    비어있나요? {ll.is_empty()}\n")

    # 배열 기반 리스트의 특징 시연
    print("=== 배열 기반 리스트의 특징 시연 ===\n")

    ll2 = ArrayBasedLinkedList(capacity=10)
    print("16. 새 리스트 생성 (capacity=10) 및 데이터 추가: A, B, C, D, E")
    for char in ['A', 'B', 'C', 'D', 'E']:
        ll2.append(char)
    print(f"    {ll2}\n")

    print("17. 내부 구조 시각화")
    print(ll2.visualize_structure())
    print()

    print("18. 중간 노드 삭제 (B 삭제)")
    ll2.delete('B')
    print(f"    결과: {ll2}")
    print()

    print("19. 삭제 후 내부 구조 (B가 사용한 인덱스가 free list로 반환됨)")
    print(ll2.visualize_structure())
    print()

    print("20. 새 데이터 추가 (X 추가) - free list에서 재사용")
    ll2.append('X')
    print(f"    결과: {ll2}")
    print()

    print("21. 추가 후 내부 구조 (free list에서 가져온 인덱스 재사용)")
    print(ll2.visualize_structure())
    print()

    print("22. 용량 초과 테스트")
    ll3 = ArrayBasedLinkedList(capacity=3)
    try:
        ll3.append(1)
        ll3.append(2)
        ll3.append(3)
        print("    3개 추가 성공")
        ll3.append(4)  # 용량 초과
    except OverflowError as e:
        print(f"    예상된 에러 발생: {e}")
