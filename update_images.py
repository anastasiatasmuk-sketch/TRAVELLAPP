from pymongo import MongoClient

def update_images():
    # 1. Підключення до бази (таке ж як у твоєму Container)
    client = MongoClient("mongodb://localhost:27017/")
    db = client["travel_db"]
    collection = db["places"]

    # 2. Список міст та нових посилань
    new_images = {
        "Церматт": "https://tripmydream.cc/travelhub/travel/blocks/21/5626/block_215626.jpg?v1",
        "Барселона": "https://kiyavia.com/files/cities/barselona/1.Sagrada_Familia_1000.jpg",
        "Анталія": "https://etnosvit.com/wp-content/uploads/Antaliya-Turtsiya.jpg",
        "Вінниця": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cc/VinnytsiaCityTower.jpg/330px-VinnytsiaCityTower.jpg",
        "Краків": "https://zakavto.com.ua/images/data/Krakow.jpg",
        "Лос-Анджелес": "https://triplook.me/media/resorts/photo/b/0/247.jpg",
        "Афіни": "https://up-study.ua/storage/media/1622/conversions/koli-krasche-vidviduvati-afini-schob-pobachiti-misto-u-vsij-krasi-default.jpg",
        "Кам'янець-Подільський": "https://tamtour.com.ua/image/410/003/e1141d8077f72563dfbb304ca0c76b59-01-kamenets-podolskiy-depositphotos-41792869-original.jpg"
    }

    # 3. Оновлення
    for name, url in new_images.items():
        result = collection.update_one({"name": name}, {"$set": {"img_url": url}})
        if result.modified_count > 0:
            print(f"✅ Оновлено: {name}")
        else:
            print(f"⚠️ Не знайдено або не змінено: {name}")

if __name__ == "__main__":
    update_images()