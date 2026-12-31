def generate_anchors(feature_size,image_size,scales,aspect_ratios):
    stride=image_size/feature_size
    out=[]
    for i in range(feature_size):
        for j in range(feature_size):
            cx,cy=(j+0.5)*stride,(i+0.5)*stride
            for s in scales:
                for r in aspect_ratios:
                    w,h=s*r**0.5,s/r**0.5
                    out.append([float(cx-w/2),float(cy-h/2),float(cx+w/2),float(cy+h/2)])
    return out