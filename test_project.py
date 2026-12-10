# -*- coding: utf-8 -*-
import pytest
import main
import config


설정 = config.설정()


def 행_만들기(과목, 시간):
    return {
        "날짜": "2026-12-10",
        "과목": 과목,
        "시간": 시간
    }


# 테스트 1: 존재하지 않는 파일
def test_파일_없음(tmp_path):
    with pytest.raises(FileNotFoundError):
        main.읽기(tmp_path / "없는파일.csv")


# 테스트 2: 빈 수치 제외
def test_빈_수치():
    남김, 버림 = main.정제(
        [행_만들기("수학", "")], 설정
    )
    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1


# 테스트 3: 숫자가 아닌 수치 제외
def test_잘못된_수치():
    남김, 버림 = main.정제(
        [행_만들기("수학", "abc")], 설정
    )
    assert 남김 == []
    assert 버림["숫자가 아님"] == 1


# 테스트 4: 최솟값 0분 포함
def test_최솟값():
    남김, 버림 = main.정제(
        [행_만들기("수학", "0")], 설정
    )
    assert len(남김) == 1
    assert 남김[0][2] == 0
    assert 버림["범위 밖"] == 0


# 테스트 5: 최댓값 600분 포함
def test_최댓값():
    남김, 버림 = main.정제(
        [행_만들기("수학", "600")], 설정
    )
    assert len(남김) == 1
    assert 남김[0][2] == 600
    assert 버림["범위 밖"] == 0


# 테스트 6: 범위를 벗어난 수치 제외
def test_범위_초과():
    남김, 버림 = main.정제(
        [행_만들기("수학", "601")], 설정
    )
    assert 남김 == []
    assert 버림["범위 밖"] == 1


# 테스트 7: 과목명 공백 제거
def test_과목명_공백():
    남김, 버림 = main.정제(
        [행_만들기(" 수 학 ", "100")], 설정
    )
    assert 남김[0][1] == "수학"


# 테스트 8: 영어 과목명 통일
def test_과목명_통일():
    행들 = [
        행_만들기("English", "100"),
        행_만들기("Math", "100"),
        행_만들기("Programming", "100")
    ]
    남김, 버림 = main.정제(행들, 설정)

    assert 남김[0][1] == "영어"
    assert 남김[1][1] == "수학"
    assert 남김[2][1] == "프로그래밍"