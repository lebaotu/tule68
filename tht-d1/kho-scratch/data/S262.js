makeLesson("S262", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "A",
        4
      ],
      [
        "set",
        "Tổng",
        0
      ],
      [
        "say",
        "Chạm số"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "set",
        "Tổng",
        [
          "+",
          [
            "var",
            "A"
          ],
          5
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Tổng"
          ],
          9
        ],
        [
          [
            "say",
            "Mở"
          ],
          [
            "send",
            "Mở"
          ]
        ],
        [
          [
            "say",
            "Lệch"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Mở"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "A",
    "Tổng"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        2
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "A",
        2
      ]
    }
  ],
  "count": 1,
  "tests": {
    "A": 4,
    "Tổng": 9,
    "say": "Mở",
    "x": -10,
    "startX": -10
  },
  "hint": "Hạ chữ số đầu:Đổi chữ số đầu từ 4 thành 2.",
  "positions": [
    [
      -10,
      0
    ],
    [
      90,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36
  ],
  "layers": [
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ổ khóa. Cộng chữ số đã chọn với 5. Khóa mở khi tổng đúng mã 9.",
    "call": "Khóa chỉ rõ tổng còn lệch",
    "alt": 4
  }
});
