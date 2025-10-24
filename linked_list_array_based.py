"""
링크드 리스트(Linked List) - 배열 기반 구현
클래스 없이 파이썬 리스트만 사용하여 연결 리스트 구현

노드 구조: [data, next_index]
- data: 노드에 저장된 데이터
- next_index: 다음 노드의 인덱스 (None이면 마지막 노드)
"""


def create_linked_list():
    """
    새로운 연결 리스트 생성

    Returns:
        dict: 연결 리스트 정보를 담은 딕셔너리
            - nodes: 모든 노드들을 저장하는 리스트
            - head: 첫 번째 노드의 인덱스 (None이면 빈 리스트)
            - free: 삭제된 노드들의 인덱스 리스트 (재사용 가능)
    """
    return {
        'nodes': [],
        'head': None,
        'free': []
    }


def is_empty(linked_list):
    """
    리스트가 비어있는지 확인

    Args:
        linked_list: 연결 리스트

    Returns:
        bool: 비어있으면 True, 아니면 False
    """
    return linked_list['head'] is None


def size(linked_list):
    """
    리스트의 크기 반환

    Args:
        linked_list: 연결 리스트

    Returns:
        int: 노드의 개수
    """
    if is_empty(linked_list):
        return 0

    count = 0
    current_idx = linked_list['head']

    while current_idx is not None:
        count += 1
        current_idx = linked_list['nodes'][current_idx][1]

    return count


def append(linked_list, data):
    """
    리스트 끝에 새로운 노드 추가

    Args:
        linked_list: 연결 리스트
        data: 추가할 데이터
    """
    # 새 노드 생성 [data, next_index]
    new_node = [data, None]

    # 재사용 가능한 인덱스가 있으면 사용, 없으면 새로 추가
    if linked_list['free']:
        new_idx = linked_list['free'].pop()
        linked_list['nodes'][new_idx] = new_node
    else:
        linked_list['nodes'].append(new_node)
        new_idx = len(linked_list['nodes']) - 1

    # 리스트가 비어있으면 head로 설정
    if is_empty(linked_list):
        linked_list['head'] = new_idx
        return

    # 마지막 노드 찾기
    current_idx = linked_list['head']
    while linked_list['nodes'][current_idx][1] is not None:
        current_idx = linked_list['nodes'][current_idx][1]

    # 마지막 노드의 next를 새 노드로 설정
    linked_list['nodes'][current_idx][1] = new_idx


def prepend(linked_list, data):
    """
    리스트 맨 앞에 새로운 노드 추가

    Args:
        linked_list: 연결 리스트
        data: 추가할 데이터
    """
    # 새 노드 생성
    new_node = [data, linked_list['head']]

    # 재사용 가능한 인덱스가 있으면 사용
    if linked_list['free']:
        new_idx = linked_list['free'].pop()
        linked_list['nodes'][new_idx] = new_node
    else:
        linked_list['nodes'].append(new_node)
        new_idx = len(linked_list['nodes']) - 1

    # head를 새 노드로 설정
    linked_list['head'] = new_idx


def insert(linked_list, data, position):
    """
    특정 위치에 노드 삽입

    Args:
        linked_list: 연결 리스트
        data: 삽입할 데이터
        position: 삽입할 위치 (0부터 시작)

    Raises:
        IndexError: 위치가 유효하지 않을 경우
    """
    list_size = size(linked_list)

    if position < 0 or position > list_size:
        raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

    if position == 0:
        prepend(linked_list, data)
        return

    # position-1 위치의 노드 찾기
    current_idx = linked_list['head']
    for _ in range(position - 1):
        current_idx = linked_list['nodes'][current_idx][1]

    # 새 노드 생성
    next_idx = linked_list['nodes'][current_idx][1]
    new_node = [data, next_idx]

    # 재사용 가능한 인덱스가 있으면 사용
    if linked_list['free']:
        new_idx = linked_list['free'].pop()
        linked_list['nodes'][new_idx] = new_node
    else:
        linked_list['nodes'].append(new_node)
        new_idx = len(linked_list['nodes']) - 1

    # 이전 노드의 next를 새 노드로 설정
    linked_list['nodes'][current_idx][1] = new_idx


def delete(linked_list, data):
    """
    첫 번째로 발견된 data 값을 가진 노드 삭제

    Args:
        linked_list: 연결 리스트
        data: 삭제할 데이터

    Returns:
        bool: 삭제 성공 시 True, 실패 시 False
    """
    if is_empty(linked_list):
        return False

    # 첫 번째 노드가 삭제 대상인 경우
    head_idx = linked_list['head']
    if linked_list['nodes'][head_idx][0] == data:
        linked_list['head'] = linked_list['nodes'][head_idx][1]
        linked_list['free'].append(head_idx)
        return True

    # 중간 또는 끝 노드 삭제
    current_idx = head_idx
    while linked_list['nodes'][current_idx][1] is not None:
        next_idx = linked_list['nodes'][current_idx][1]
        if linked_list['nodes'][next_idx][0] == data:
            # 다음 노드 건너뛰기
            linked_list['nodes'][current_idx][1] = linked_list['nodes'][next_idx][1]
            linked_list['free'].append(next_idx)
            return True
        current_idx = next_idx

    return False


def delete_at(linked_list, position):
    """
    특정 위치의 노드 삭제

    Args:
        linked_list: 연결 리스트
        position: 삭제할 위치 (0부터 시작)

    Raises:
        IndexError: 위치가 유효하지 않을 경우
    """
    list_size = size(linked_list)

    if position < 0 or position >= list_size:
        raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

    # 첫 번째 노드 삭제
    if position == 0:
        head_idx = linked_list['head']
        linked_list['head'] = linked_list['nodes'][head_idx][1]
        linked_list['free'].append(head_idx)
        return

    # position-1 위치의 노드 찾기
    current_idx = linked_list['head']
    for _ in range(position - 1):
        current_idx = linked_list['nodes'][current_idx][1]

    # 삭제할 노드
    delete_idx = linked_list['nodes'][current_idx][1]
    # 삭제할 노드 건너뛰기
    linked_list['nodes'][current_idx][1] = linked_list['nodes'][delete_idx][1]
    linked_list['free'].append(delete_idx)


def search(linked_list, data):
    """
    데이터를 가진 노드를 검색

    Args:
        linked_list: 연결 리스트
        data: 검색할 데이터

    Returns:
        int: 노드의 위치 인덱스, 없으면 -1
    """
    current_idx = linked_list['head']
    position = 0

    while current_idx is not None:
        if linked_list['nodes'][current_idx][0] == data:
            return position
        current_idx = linked_list['nodes'][current_idx][1]
        position += 1

    return -1


def get(linked_list, position):
    """
    특정 위치의 데이터 반환

    Args:
        linked_list: 연결 리스트
        position: 가져올 위치 (0부터 시작)

    Returns:
        데이터 값

    Raises:
        IndexError: 위치가 유효하지 않을 경우
    """
    list_size = size(linked_list)

    if position < 0 or position >= list_size:
        raise IndexError(f"인덱스 범위를 벗어났습니다: {position}")

    current_idx = linked_list['head']
    for _ in range(position):
        current_idx = linked_list['nodes'][current_idx][1]

    return linked_list['nodes'][current_idx][0]


def reverse(linked_list):
    """
    리스트를 역순으로 뒤집기

    Args:
        linked_list: 연결 리스트
    """
    if is_empty(linked_list):
        return

    prev_idx = None
    current_idx = linked_list['head']

    while current_idx is not None:
        next_idx = linked_list['nodes'][current_idx][1]
        linked_list['nodes'][current_idx][1] = prev_idx
        prev_idx = current_idx
        current_idx = next_idx

    linked_list['head'] = prev_idx


def clear(linked_list):
    """
    리스트의 모든 노드 삭제

    Args:
        linked_list: 연결 리스트
    """
    linked_list['nodes'] = []
    linked_list['head'] = None
    linked_list['free'] = []


def to_list(linked_list):
    """
    연결 리스트를 일반 파이썬 리스트로 변환

    Args:
        linked_list: 연결 리스트

    Returns:
        list: 데이터들의 리스트
    """
    result = []
    current_idx = linked_list['head']

    while current_idx is not None:
        result.append(linked_list['nodes'][current_idx][0])
        current_idx = linked_list['nodes'][current_idx][1]

    return result


def print_list(linked_list):
    """
    연결 리스트를 보기 좋게 출력

    Args:
        linked_list: 연결 리스트
    """
    if is_empty(linked_list):
        print("[]")
        return

    result = []
    current_idx = linked_list['head']

    while current_idx is not None:
        result.append(str(linked_list['nodes'][current_idx][0]))
        current_idx = linked_list['nodes'][current_idx][1]

    print("[" + " -> ".join(result) + "]")


def print_internal_structure(linked_list):
    """
    연결 리스트의 내부 구조를 출력 (디버깅용)

    Args:
        linked_list: 연결 리스트
    """
    print(f"Head: {linked_list['head']}")
    print(f"Free indices: {linked_list['free']}")
    print("Nodes:")
    for idx, node in enumerate(linked_list['nodes']):
        marker = " <-- HEAD" if idx == linked_list['head'] else ""
        print(f"  [{idx}] = [data: {node[0]}, next: {node[1]}]{marker}")


# 사용 예시
if __name__ == "__main__":
    print("=== 배열 기반 링크드 리스트 테스트 ===\n")

    # 연결 리스트 생성
    ll = create_linked_list()

    # 데이터 추가
    print("1. append로 데이터 추가: 1, 2, 3")
    append(ll, 1)
    append(ll, 2)
    append(ll, 3)
    print("   결과: ", end="")
    print_list(ll)
    print(f"   길이: {size(ll)}\n")

    # 맨 앞에 추가
    print("2. prepend로 맨 앞에 0 추가")
    prepend(ll, 0)
    print("   결과: ", end="")
    print_list(ll)
    print(f"   길이: {size(ll)}\n")

    # 중간에 삽입
    print("3. insert로 인덱스 2에 1.5 삽입")
    insert(ll, 1.5, 2)
    print("   결과: ", end="")
    print_list(ll)
    print(f"   길이: {size(ll)}\n")

    # 검색
    print("4. search로 1.5 검색")
    idx = search(ll, 1.5)
    print(f"   위치: {idx}\n")

    # 특정 위치 데이터 가져오기
    print("5. get으로 인덱스 2의 데이터 가져오기")
    data = get(ll, 2)
    print(f"   데이터: {data}\n")

    # 삭제
    print("6. delete로 1.5 삭제")
    delete(ll, 1.5)
    print("   결과: ", end="")
    print_list(ll)
    print(f"   길이: {size(ll)}\n")

    # 리스트로 변환
    print("7. to_list로 일반 리스트로 변환")
    python_list = to_list(ll)
    print(f"   결과: {python_list}\n")

    # 역순 뒤집기
    print("8. reverse로 리스트 뒤집기")
    reverse(ll)
    print("   결과: ", end="")
    print_list(ll)
    print()

    # 특정 위치 삭제
    print("9. delete_at로 인덱스 1 삭제")
    delete_at(ll, 1)
    print("   결과: ", end="")
    print_list(ll)
    print(f"   길이: {size(ll)}\n")

    # 내부 구조 출력
    print("10. 내부 구조 확인")
    print_internal_structure(ll)
    print()

    # 비어있는지 확인
    print("11. is_empty 확인")
    print(f"    비어있나요? {is_empty(ll)}\n")

    # 모두 삭제
    print("12. clear로 모든 데이터 삭제")
    clear(ll)
    print("    결과: ", end="")
    print_list(ll)
    print(f"    비어있나요? {is_empty(ll)}\n")

    # 재사용 테스트
    print("13. 노드 재사용 테스트")
    print("    10, 20, 30 추가")
    append(ll, 10)
    append(ll, 20)
    append(ll, 30)
    print("    결과: ", end="")
    print_list(ll)

    print("    20 삭제")
    delete(ll, 20)
    print("    결과: ", end="")
    print_list(ll)

    print("    25 추가 (삭제된 공간 재사용)")
    append(ll, 25)
    print("    결과: ", end="")
    print_list(ll)

    print("\n    최종 내부 구조:")
    print_internal_structure(ll)
