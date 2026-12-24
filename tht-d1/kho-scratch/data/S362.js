makeLesson("S362", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Tầng",
        1
      ],
      [
        "set",
        "Sáng",
        1
      ],
      [
        "say",
        "Chạm cửa"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Sáng"
          ],
          [
            "var",
            "Tầng"
          ]
        ],
        [
          [
            "say",
            "Chào"
          ],
          [
            "send",
            "Mở"
          ]
        ],
        [
          [
            "say",
            "Nhầm"
          ]
        ]
      ]
    ],
    [
      2,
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
    "Tầng",
    "Sáng"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Sáng",
        2
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Tầng": 1,
    "Sáng": 1,
    "say": "Chào",
    "x": -20,
    "startX": -20
  },
  "hint": "Đổi buổi:Đổi buổi từ 1 thành 2.",
  "positions": [
    [
      -20,
      0
    ],
    [
      90,
      30
    ],
    [
      10,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    40
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Tầng một chỉ chào khi buổi là sáng.",
    "call": "Cửa cuối phát lại lời chào đã học",
    "alt": 4
  }
});
