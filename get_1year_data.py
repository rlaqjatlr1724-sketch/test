from Upbit_def import UpbitDataCollector
import time


print("=" * 50)
print("업비트 데이터 수집 시작")
print("=" * 50)

collector = UpbitDataCollector()

# 수집할 코인 리스트 (시가총액 상위)
target_coins = [
    'KRW-BTC',
    'KRW-ETH',
    'KRW-SOL',
    'KRW-NEAR',
    'KRW-TIA',
    'KRW-POL'
]
### 📊 수집 대상
# BTC, SOL, NEAR, TIA, POL

# 각 코인별 데이터 수집
for market in target_coins:
    print(f"\n📊 {market} 데이터 수집 중...")

    # 최근 365일 데이터 수집
    df = collector.get_multiple_periods(market, interval='days', days=365)

    if df is not None:
        # CSV로 저장
        collector.save_to_csv(df, market)

        # 간단한 통계 출력
        print(f"  기간: {df['datetime'].iloc[0]} ~ {df['datetime'].iloc[-1]}")
        print(f"  평균 거래량: {df['volume'].mean():,.0f}")
        print(f"  가격 범위: {df['close'].min():,.0f} ~ {df['close'].max():,.0f}")

    time.sleep(0.2)  # API 제한 방지

print("\n" + "=" * 50)
print("✅ 모든 데이터 수집 완료!")
print(f"📁 저장 위치: ./data/ 폴더")
print("=" * 50)


### 📊 수집 대상
# BTC, SOL, NEAR, TIA, POL