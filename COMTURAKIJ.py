#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="COMTURAKIJ SHOP",
    page_icon="🖥️"
)

#กำหนดราคาอุปกรณ์
prices = {
    "VGA RTX5090":120000,
    "CPU Ryzen7 9800X3D":17550,
    "RAM DDR5 64GB":32000
}

#แสดงหัวข้อเว็บไซต์
st.title("🖥️COMTURAKIJ SHOP")
st.write("ระบบจำหน่ายอุปกรณ์คอมพิวเตอร์ออนไลน์")

st.divider()

#แสดงประเภทอุปกรณ์
st.subheader("ประเภทอุปกรณ์")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("VGA RTX5090")
  st.write("1200000 บาท")

with col2:
  st.info("CPU Ryzen7 9800X3D")
  st.write("17550 บาท")

with col3:
  st.info("RAM DDR5 64GB")
  st.write("32000 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
Unit = st.selectbox(
    "เลือกประเภทอุปกรณ์",
    ["VGA RTX5090","CPU Ryzen7 9800X3D","RAM DDR5 64GB"]
)
quantity = st.number_input(
    "จำนวนสินค้า",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาอุปกรณ์
price = prices[Unit]
total = price * quantity

st.write("ราคาต่อชิ้น: ",price,"บาท")
st.write("จำนวน: ",quantity,"ชิ้น")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้ออุปกรณ์เรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทอุปกรณ์:",Unit)
    st.write("จำนวน:",quantity,"ชิ้น")
    st.write("ราคาต่อชิ้น:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("COMTURAKIJ SHOP")
