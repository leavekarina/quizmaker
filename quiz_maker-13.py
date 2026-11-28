# === Stage 13: Постраничный вывод ===
# Project: QuizMaker
page_size = 20


def get_page_number(user_input, total_pages):
    try:
        page = int(user_input)
        if page < 1:
            return 1
        return page if page <= total_pages else total_pages
    except ValueError:
        return 1


def validate_page_size(user_input, min_size=1, max_size=100):
    try:
        size = int(user_input)
        if size < min_size:
            return min_size
        if size > max_size:
            return max_size
        return size
    except ValueError:
        return min_size


def build_pagination(current_page, page_size, total_questions):
    total_pages = (total_questions + page_size - 1) // page_size
    total_pages = max(total_pages, 1)
    start_index = (current_page - 1) * page_size
    end_index = min(start_index + page_size, total_questions)
    return {
        "current_page": current_page,
        "total_pages": total_pages,
        "page_size": page_size,
        "start_index": start_index,
        "end_index": end_index,
    }


def display_pagination(page_info):
    start = page_info["start_index"] + 1
    end = page_info["end_index"]
    print(f"Показаны вопросы {start}-{end} из {page_info['total_questions']}")
    print(f"Страница {page_info['current_page']} из {page_info['total_pages']}")
    print(f"Размер страницы: {page_info['page_size']}")
