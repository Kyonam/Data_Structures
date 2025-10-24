"""
링크드 리스트(Linked List) 구현
단일 연결 리스트를 클래스 기반으로 구현
"""


class Node:
    """링크드 리스트의 노드를 표현하는 클래스"""

    def __init__(self, data):
        """
        노드 초기화

        Args:
            data: 노드에 저장할 데이터
        """
        self.data = data
        self.next = None


class LinkedList:
    """단일 연결 리스트 클래스"""

    def __init__(self):
        """링크드 리스트 초기화"""
        self.head = None
        self._size = 0

    def is_empty(self):
        """
        리스트가 비어있는지 확인

        Returns:
            bool: 비어있으면 True, 아니면 False
        """
        return self.head is None

    def append(self, data):
        """
        리스트 끝에 새로운 노드 추가

        Args:
            data: 추가할 데이터
        """
        new_node = Node(data)
        self._size += 1

        if self.is_empty():
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        """
        리스트 맨 앞에 새로운 노드 추가

        Args:
            data: 추가할 데이터
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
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

        new_node = Node(data)
        current = self.head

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

        # 첫 번째 노드가 삭제 대상인 경우
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True

        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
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

        if position == 0:
            self.head = self.head.next
            self._size -= 1
            return

        current = self.head
        for _ in range(position - 1):
            current = current.next

        current.next = current.next.next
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

        while current:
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

        current = self.head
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
        current = self.head
        while current:
            result.append(str(current.data))
            current = current.next

        return "[" + " -> ".join(result) + "]"

    def __repr__(self):
        """리스트의 표현"""
        return f"LinkedList({str(self)})"

    def __iter__(self):
        """
        리스트를 반복 가능하게 만듦

        Yields:
            노드의 데이터
        """
        current = self.head
        while current:
            yield current.data
            current = current.next

    def reverse(self):
        """리스트를 역순으로 뒤집기"""
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def clear(self):
        """리스트의 모든 노드 삭제"""
        self.head = None
        self._size = 0


# 사용 예시
if __name__ == "__main__":
    # 링크드 리스트 생성
    ll = LinkedList()

    print("=== 링크드 리스트 테스트 ===\n")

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

    # 검색
    print("4. search로 1.5 검색")
    index = ll.search(1.5)
    print(f"   위치: {index}\n")

    # 특정 위치 데이터 가져오기
    print("5. get으로 인덱스 2의 데이터 가져오기")
    data = ll.get(2)
    print(f"   데이터: {data}\n")

    # 삭제
    print("6. delete로 1.5 삭제")
    ll.delete(1.5)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 반복
    print("7. 리스트 순회 (for loop)")
    print("   ", end="")
    for item in ll:
        print(item, end=" ")
    print("\n")

    # 역순 뒤집기
    print("8. reverse로 리스트 뒤집기")
    ll.reverse()
    print(f"   결과: {ll}\n")

    # 특정 위치 삭제
    print("9. delete_at로 인덱스 1 삭제")
    ll.delete_at(1)
    print(f"   결과: {ll}")
    print(f"   길이: {len(ll)}\n")

    # 비어있는지 확인
    print("10. is_empty 확인")
    print(f"    비어있나요? {ll.is_empty()}\n")

    # 모두 삭제
    print("11. clear로 모든 데이터 삭제")
    ll.clear()
    print(f"    결과: {ll}")
    print(f"    비어있나요? {ll.is_empty()}")
