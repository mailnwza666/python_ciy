# while True:
#     ราคา = []
#     print(' 🥛 welcome to cafe mai 🥛 ')
#     print('-------------------------------------------------------')
#     print('1.Espresso - 35 bobux')
#     print('2.Americano - 45 bobux')
#     print('3.Latte - 30 bobux')
#     print('4.Cappuccino - 35 bobux')
#     print('5.Mocha - 40 bobux')
#     print('6.Macchiato - 40 bobux')
#     print('7.Dirty Coffee - 30 bobux')
#     print('-------------------------------------------------------')
#     เมนู = input('เลือกเมนู (1-7):')
#     if เมนู == '1':
#         print('คุณเลือกEspresso')
#         ราคา.append(35)
#     elif เมนู == '2':
#         print('คุณเลือกAmericano')
#         ราคา.append(45)
#     elif เมนู == '3':
#         print('คุณเลือกLatte')
#         ราคา.append(30)
#     elif เมนู == '4':
#         print('คุณเลือกCappuccino')
#         ราคา.append(35)
#     elif เมนู == '5':
#         print('คุณเลือกMocha')
#         ราคา.append(40)
#     elif เมนู == '6':
#         print('คุณเลือกMacchiato')
#         ราคา.append(40)
#     elif เมนู == '7':
#         print('คุณเลือกDirty Coffee')
#         ราคา.append(30)
#     else:
#         print('ไม่มีอยู่ในเมนู')
    
#     print('1.Almond Milk - 5 bobux')
#     print('2.Oat Milk - 5 bobux')
#     print('3.Soy Milk - 5 bobux')
#     print('4.ไม่เพิ่ม - 0 bobux')
#     นม = input('เพิ่มนมไหมจาก (1-4): ')
#     if นม == '1':
#         print('คุณเพิ่มAlmond Milk')
#         ราคา.append(5)
#     elif นม == '2':
#         print('คุณเพิ่มOat Milk')
#         ราคา.append(5)
#     elif นม == '3':
#         print('คุณเพิ่มSoy Milk')
#         ราคา.append(5)
#     elif นม == '4':
#         print('คุณไม่เพิ่ม')
#     else:
#         print('ไม่มีอยู่ในเมนู')
    
#     print('1.ร้อน - 5 bobux')
#     print('2.เย็น - 10 bobux')
#     print('3.ปั่น - 15 bobux')
#     อุณหภูมิ = input('เลือกจาก (1-3): ')
#     if อุณหภูมิ == '1':
#         print('คุณเลือกร้อน')
#         ราคา.append(5)
#     elif อุณหภูมิ == '2':
#         print('คุณเลือกเย็น')
#         ราคา.append(10)
#     elif อุณหภูมิ == '3':
#         print('คุณเลือกปั่น')
#         ราคา.append(15)
#     else:
#         print('ไม่มีอยู่ในเมนู')
    
#     print('1.ไม่หวาน - 0 bobux')
#     print('2.หวานน้อย - 5 bobux')
#     print('3.หวานปานกลาง - 5 bobux')
#     print('4.หวานมาก - 5 bobux')
#     sweet = input('ความหวานจาก(1-4): ')
#     if sweet == '1':
#         print('คุณเลือกไม่หวาน')
#     elif sweet == '2':
#         print('คุณเลือกหวานน้อย')
#         ราคา.append(5)
#     elif sweet == '3':
#         print('คุณเลือกหวานปานกลาง')
#         ราคา.append(5)
#     elif sweet == '4':
#         print('คุณไม่เลือกหวานมาก')
#         ราคา.append(5)
#     else:
#         print('ไม่มีอยู่ในเมนู')

#     print('1.ไซรัปคาลาเมล - 5 bobux')
#     print('2.ไซรัปวานิลลา - 5 bobux')
#     print('3.ไซรัปมิ้นต์ - 5 bobux')
#     print('4.ไม่ใส่ - 0 bobux')
#     ไซรัป  = input('เลือกไซรัปจาก(1-4): ')
#     if sweet == '1':
#         print('คุณเลือกไซรัปคาลาเมล')
#         ราคา.append(5)
#     elif sweet == '2':
#         print('คุณเลือกไซรัปวานิลลา')
#         ราคา.append(5)
#     elif sweet == '3':
#         print('คุณเลือกไซรัปมิ้นต์')
#         ราคา.append(5)
#     elif sweet == '4':
#         print('คุณไม่เลือกไม่ใส่ไซรัป')
#     else:
#         print('ไม่มีอยู่ในเมนู')

#     print(ราคา)
#     แก้ว = int(input('สั่งกี่แก้ว'))
#     ราคารวม = sum(ราคา)
#     ราคาทั้งหมด = (แก้ว * ราคารวม)
#     print(ราคาทั้งหมด)
#     print('1.สั่งใหม่')
#     print('2.ไม่สั่งใหม่')
#     สั่งใหม่ = input('จะสั่งใหม่ไหมจาก(1-2): ')
#     if สั่งใหม่ == '1':
#         print('กลับไปใหม่')
#     elif สั่งใหม่ == '2':
#         print('ที่คุณสั่งได้แล้ว')
#         break
