sed -i '/enum fb_visual_t visual;/a \	struct fb_var_screeninfo vinfo;' fb/common.h

sed -i 's/return true;/info->vinfo = vinfo;\n\treturn true;/' fb/linux.h
cat << 'EOF' >> fb/linux.h

void fb_pan_display(int fd, struct fb_var_screeninfo *vinfo)
{
	vinfo->xoffset = 0;
	vinfo->yoffset = 0;
	ioctl(fd, FBIOPAN_DISPLAY, vinfo);
}
EOF

sed -i '/for (int line = 0; line < term->lines; line++)/,/}/ {
    /}/i \	fb_pan_display(fb->fd, &fb->info.vinfo);
}' fb/common.h
sed -i '1i #include <linux/fb.h>' fb/common.h
