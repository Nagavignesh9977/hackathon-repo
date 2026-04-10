from icrawler.builtin import BingImageCrawler
import os

# Create dataset folders
os.makedirs("dataset/accident", exist_ok=True)
os.makedirs("dataset/no_accident", exist_ok=True)

print("Downloading accident images...")

accident_crawler = BingImageCrawler(storage={'root_dir': 'dataset/accident'})
accident_crawler.crawl(
   keyword="multi vehicle accident highway",
    max_num=200
)

print("Downloading normal traffic images...")

normal_crawler = BingImageCrawler(storage={'root_dir': 'dataset/no_accident'})
normal_crawler.crawl(
   keyword="cctv  car parked photos",
    max_num=200
)

print("✅ Done!")