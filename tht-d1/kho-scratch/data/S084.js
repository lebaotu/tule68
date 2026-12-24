makeLesson("S084", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Viết"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Khớp",
        0
      ],
      [
        "repeat",
        3,
        [
          [
            "set",
            "Mã",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Khách"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "set",
            "GiờTạm",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Khách"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Mã"
              ],
              [
                "var",
                "Số"
              ]
            ],
            [
              [
                "set",
                "Tên",
                [
                  "var",
                  "Mã"
                ]
              ],
              [
                "set",
                "Giờ",
                [
                  "var",
                  "GiờTạm"
                ]
              ],
              [
                "add",
                "Khớp",
                1
              ]
            ],
            [
              [
                "add",
                "Khớp",
                0
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Khớp"
          ],
          1
        ],
        [
          [
            "set",
            "Lời",
            [
              "join",
              [
                "join",
                [
                  "var",
                  "Tên"
                ],
                " giờ "
              ],
              [
                "var",
                "Giờ"
              ]
            ]
          ],
          [
            "send",
            "Trao"
          ]
        ],
        [
          [
            "set",
            "Lời",
            0
          ],
          [
            "say",
            "Thiếu"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Số",
        2
      ],
      [
        "set",
        "Khớp",
        0
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "set",
        "Tên",
        0
      ],
      [
        "set",
        "Lời",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "wipe",
        "Khách"
      ],
      [
        "push",
        1,
        "Khách"
      ],
      [
        "push",
        9,
        "Khách"
      ],
      [
        "push",
        2,
        "Khách"
      ],
      [
        "push",
        10,
        "Khách"
      ],
      [
        "push",
        3,
        "Khách"
      ],
      [
        "push",
        14,
        "Khách"
      ],
      [
        "go",
        -40,
        0
      ],
      [
        "say",
        "Chọn khách"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Viết"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Trao"
      ],
      [
        "go",
        -30,
        0
      ],
      [
        "say",
        [
          "var",
          "Lời"
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Trao"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Giờ"
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Trao"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "push",
        [
          "var",
          "Giờ"
        ],
        "Dãy"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Số",
    "Khớp",
    "Giờ",
    "Tên",
    "Lời",
    "i",
    "Mã",
    "GiờTạm",
    "Biển"
  ],
  "lists": {
    "Dãy": [],
    "Khách": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Mã",
    "GiờTạm"
  ],
  "bugs": [
    {
      "path": [
        1,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Số",
        4
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Số": 2,
    "Khớp": 1,
    "Giờ": 10,
    "Tên": 2,
    "Lời": "2 giờ 10",
    "Biển": 10,
    "list": "10",
    "say": "2 giờ 10",
    "x": -40,
    "startX": -40,
    "other": -30,
    "otherY": 0
  },
  "hint": "Khách không có tên:Đổi mã khách cần mời từ 2 thành 4.",
  "positions": [
    [
      -40,
      0
    ],
    [
      80,
      20
    ],
    [
      -130,
      60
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
    36,
    40
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Chọn một khách, ghép mã khách với giờ vào thư, rồi trao tận tay để khách xác nhận đúng lời mời.",
    "call": "Khách xác nhận lời mời riêng",
    "alt": 4
  },
  "dense": true
});
