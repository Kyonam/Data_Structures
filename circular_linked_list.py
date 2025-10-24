"""
원형 연결 리스트(Circular Linked List) 구현
단일 연결 리스트를 기반으로 한 원형 연결 리스트
마지막 노드가 첫 번째 노드를 가리키는 구조
"""


class Node:
    """원형 연결 리스트의 노드를 표현하는 클래스"""

    def __init__(self, data):
        """
        노드 초기화

        Args:
            data: 노드에 저장할 데이터
        """
        self.data = data
        self.next = None


class CircularLinkedList:
    """원형 연결 리스트 클래스"""

    def __init__(self):
        """원형 연결 리스트 초기화"""
        self.tail = None  # tail을 사용하면 append와 prepend가 모두 O(1)
        self._size = 0

    def is_empty(self):
        """
        리스트가 비어있는지 확인

        Returns:
            bool: 비어있으면 True, 아니면 False
        """
        return self.tail is None

    def append(self, data):
        """
        리스트 끝에 새로운 노드 추가 (O(1))

        Args:
            data: 추가할 데이터
        """
        new_node = Node(data)

        if self.is_empty():
            self.tail = new_node
            new_node.next = new_node  # 자기 자신을 가리킴
        else:
            new_node.next = self.tail.next  # 새 노드가 head를 가리킴
            self.tail.next = new_node  # 기존 tail이 새 노드를 가리킨다
            self.tail = new_node  # tail을 새 노드로 업데이트

        self._size += 1

    def prepend(self, data):
        """
        리스트 맨 앞에 새로운 노드 추가 (O(1))

        Args:
            data: 추가할 데이터
        """
        new_node = Node(data)

        if self.is_empty():
            self.tail = new_node
            new_node.next = new_node  # 자기 자신을 가리킴
        else:
            new_node.next = self.tail.next  # 새 노드가 head를 가리킴
            self.tail.next = new_node  # tail이 새 노드를 가리킴 (새 노드가 head가 됨)

        self._size += 1

    def insert(self, data, position):
        """
        특정 위치에 노드 삽입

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

        if position == self._size:
            self.append(data)
            return

        new_node = Node(data)
        current = self.tail.next  # head부터 시작

        for _ in range(position - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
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

        current = self.tail.next  # head
        prev = self.tail

        # 리스트를 한 바퀴 순회
        for _ in range(self._size):
            if current.data == data:
                # 노드가 하나만 있는 경우
                if self._size == 1:
                    self.tail = None
                else:
                    prev.next = current.next
                    # 삭제하는 노드가 tail인 경우
                    if current == self.tail:
                        self.tail = prev

                self._size -= 1
                return True

            prev = current
            current = current.next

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

        current = self.tail.next  # head
        prev = self.tail

        # 삭제할 노드까지 이동
        for _ in range(position):
            prev = current
            current = current.next

        # 노드가 하나만 있는 경우
        if self._size == 1:
            self.tail = None
        else:
            prev.next = current.next
            # 삭제하는 노드가 tail인 경우
            if current == self.tail:
                self.tail = prev

        self._size -= 1

    def search(self, data):
        """
        데이터를 가진 노드를 검색

        Args:
            data: 검색할 데이터

        Returns:
            int: 노드의 인덱스, 없으면 -1
        """
        if self.is_empty():
            return -1

        current = self.tail.next  # head
        index = 0

        for _ in range(self._size):
            if current.data == data:
                return index
            current = current.next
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

        current = self.tail.next  # head
        for _ in range(position):
            current = current.next

        return current.data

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
        current = self.tail.next  # head

        for _ in range(self._size):
            result.append(str(current.data))
            current = current.next

        return "[" + " -> ".join(result) + " -> (head)]"

    def __repr__(self):
        """리스트의 표현"""
        return f"CircularLinkedList({str(self)})"

    def __iter__(self):
        """
        리스트를 반복 가능하게 만듦

        Yields:
            노드의 데이터
        """
        if self.is_empty():
            return

        current = self.tail.next  # head
        for _ in range(self._size):
            yield current.data
            current = current.next

    def reverse(self):
        """리스트를 역순으로 뒤집기"""
        if self.is_empty() or self._size == 1:
            return

        prev = self.tail
        current = self.tail.next  # head
        head = current

        for _ in range(self._size):
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.tail = head

    def clear(self):
        """리스트의 모든 노드 삭제"""
        self.tail = None
        self._size = 0

    def display_circular(self, rounds=2):
        """
        원형 구조를 시각화하여 여러 바퀴 출력

        Args:
            rounds: 출력할 순회 횟수 (기본값: 2)

        Returns:
            str: 원형 구조를 보여주는 문자열
        """
        if self.is_empty():
            return "[]"

        result = []
        current = self.tail.next  # head

        for _ in range(self._size * rounds):
            result.append(str(current.data))
            current = current.next

        return "[" + " -> ".join(result) + " -> ...]"


# 사용 예시
if __name__ == "__main__":
    # 원형 연결 리스트 생성
    cll = CircularLinkedList()

    print("=== 원형 연결 리스트 테스트 ===\n")

    # 데이터 추가
    print("1. append로 데이터 추가: 1, 2, 3")
    cll.append(1)
    cll.append(2)
    cll.append(3)
    print(f"   결과: {cll}")
    print(f"   길이: {len(cll)}\n")

    # 맨 앞에 추가
    print("2. prepend로 맨 앞에 0 추가")
    cll.prepend(0)
    print(f"   결과: {cll}")
    print(f"   길이: {len(cll)}\n")

    # 원형 구조 확인
    print("3. 원형 구조 확인 (2바퀴)")
    print(f"   {cll.display_circular(2)}\n")

    # 중간에 삽입
    print("4. insert로 인덱스 2에 1.5 삽입")
    cll.insert(1.5, 2)
    print(f"   결과: {cll}")
    print(f"   길이: {len(cll)}\n")

    # 검색
    print("5. search로 1.5 검색")
    index = cll.search(1.5)
    print(f"   위치: {index}\n")

    # 특정 위치 데이터 가져오기
    print("6. get으로 인덱스 2의 데이터 가져오기")
    data = cll.get(2)
    print(f"   데이터: {data}\n")

    # 삭제
    print("7. delete로 1.5 삭제")
    cll.delete(1.5)
    print(f"   결과: {cll}")
    print(f"   길이: {len(cll)}\n")

    # 반복
    print("8. 리스트 순회 (for loop)")
    print("   ", end="")
    for item in cll:
        print(item, end=" ")
    print("\n")

    # 역순 뒤집기
    print("9. reverse로 리스트 뒤집기")
    cll.reverse()
    print(f"   결과: {cll}\n")

    # 특정 위치 삭제
    print("10. delete_at로 인덱스 1 삭제")
    cll.delete_at(1)
    print(f"    결과: {cll}")
    print(f"    길이: {len(cll)}\n")

    # 비어있는지 확인
    print("11. is_empty 확인")
    print(f"    비어있나요? {cll.is_empty()}\n")

    # 원형 구조 다시 확인
    print("12. 원형 구조 확인 (3바퀴)")
    print(f"    {cll.display_circular(3)}\n")

    # 모두 삭제
    print("13. clear로 모든 데이터 삭제")
    cll.clear()
    print(f"    결과: {cll}")
    print(f"    비어있나요? {cll.is_empty()}\n")

    # 원형 연결 리스트의 장점 시연
    print("=== 원형 연결 리스트의 특징 시연 ===\n")

    cll2 = CircularLinkedList()
    print("14. 새 리스트 생성 및 데이터 추가: A, B, C, D")
    for char in ['A', 'B', 'C', 'D']:
        cll2.append(char)
    print(f"    {cll2}\n")

    print("15. 원형 구조 시각화 (4바퀴 순회)")
    print(f"    {cll2.display_circular(4)}\n")

    print("16. tail과 head 확인")
    print(f"    tail 데이터: {cll2.tail.data}")
    print(f"    head 데이터 (tail.next): {cll2.tail.next.data}")
    print(f"    tail의 다음 노드가 head를 가리킴: {cll2.tail.next == cll2.tail.next}")
